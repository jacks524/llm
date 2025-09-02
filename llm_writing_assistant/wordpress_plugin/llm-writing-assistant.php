<?php
/**
 * Plugin Name: LLM Writing Assistant
 * Description: Un assistant d'écriture basé sur l'IA pour aider les auteurs avec la critique, le développement de personnages et la conception d'intrigue.
 * Version: 1.0.0
 * Author: Votre Nom
 * Text Domain: llm-writing-assistant
 */

// Empêcher l'accès direct au fichier
if (!defined('ABSPATH')) {
    exit;
}

class LLM_Writing_Assistant {
    /**
     * URL de l'API backend
     */
    private $api_url;

    /**
     * Constructeur
     */
    public function __construct() {
        // Définir l'URL de l'API (à configurer dans les paramètres)
        $this->api_url = get_option('llm_writing_assistant_api_url', 'http://localhost:8000');

        // Ajouter les hooks
        add_action('admin_menu', array($this, 'add_admin_menu'));
        add_action('admin_init', array($this, 'register_settings'));
        add_action('wp_enqueue_scripts', array($this, 'enqueue_scripts'));
        add_action('admin_enqueue_scripts', array($this, 'enqueue_admin_scripts'));
        
        // Ajouter le shortcode pour afficher le chatbot
        add_shortcode('llm_writing_assistant', array($this, 'chatbot_shortcode'));
        
        // Ajouter les endpoints AJAX
        add_action('wp_ajax_llm_chat', array($this, 'ajax_chat'));
        add_action('wp_ajax_nopriv_llm_chat', array($this, 'ajax_chat'));
    }

    /**
     * Ajouter le menu d'administration
     */
    public function add_admin_menu() {
        add_menu_page(
            'LLM Writing Assistant',
            'Writing Assistant',
            'manage_options',
            'llm-writing-assistant',
            array($this, 'admin_page'),
            'dashicons-edit',
            30
        );
    }

    /**
     * Enregistrer les paramètres
     */
    public function register_settings() {
        register_setting('llm_writing_assistant', 'llm_writing_assistant_api_url');
    }

    /**
     * Page d'administration
     */
    public function admin_page() {
        ?>
        <div class="wrap">
            <h1>LLM Writing Assistant</h1>
            <form method="post" action="options.php">
                <?php settings_fields('llm_writing_assistant'); ?>
                <table class="form-table">
                    <tr>
                        <th scope="row">URL de l'API</th>
                        <td>
                            <input type="text" name="llm_writing_assistant_api_url" value="<?php echo esc_attr(get_option('llm_writing_assistant_api_url', 'http://localhost:8000')); ?>" class="regular-text" />
                            <p class="description">L'URL de l'API backend FastAPI</p>
                        </td>
                    </tr>
                </table>
                <?php submit_button(); ?>
            </form>

            <h2>Utilisation</h2>
            <p>Utilisez le shortcode <code>[llm_writing_assistant]</code> pour afficher le chatbot sur n'importe quelle page ou article.</p>
            
            <h2>Test du chatbot</h2>
            <div id="llm-writing-assistant-container">
                <?php echo $this->render_chatbot(); ?>
            </div>
        </div>
        <?php
    }

    /**
     * Charger les scripts et styles
     */
    public function enqueue_scripts() {
        wp_enqueue_style('llm-writing-assistant-css', plugin_dir_url(__FILE__) . 'css/llm-writing-assistant.css', array(), '1.0.0');
        wp_enqueue_script('llm-writing-assistant-js', plugin_dir_url(__FILE__) . 'js/llm-writing-assistant.js', array('jquery'), '1.0.0', true);
        
        wp_localize_script('llm-writing-assistant-js', 'llm_writing_assistant', array(
            'ajax_url' => admin_url('admin-ajax.php'),
            'nonce' => wp_create_nonce('llm_writing_assistant_nonce'),
            'api_url' => $this->api_url
        ));
    }

    /**
     * Charger les scripts et styles pour l'admin
     */
    public function enqueue_admin_scripts($hook) {
        if ($hook != 'toplevel_page_llm-writing-assistant') {
            return;
        }
        
        $this->enqueue_scripts();
    }

    /**
     * Shortcode pour afficher le chatbot
     */
    public function chatbot_shortcode($atts) {
        $atts = shortcode_atts(array(
            'height' => '500px',
        ), $atts, 'llm_writing_assistant');
        
        return $this->render_chatbot($atts);
    }

    /**
     * Rendre le HTML du chatbot
     */
    private function render_chatbot($atts = array()) {
        $height = isset($atts['height']) ? $atts['height'] : '500px';
        
        ob_start();
        ?>
        <div class="llm-writing-assistant" style="height: <?php echo esc_attr($height); ?>;">
            <div class="llm-writing-assistant-header">
                <h3>Writing Assistant</h3>
                <div class="llm-writing-assistant-modes">
                    <button class="llm-mode-button active" data-context="review">Review</button>
                    <button class="llm-mode-button" data-context="character">Character</button>
                    <button class="llm-mode-button" data-context="plot">Plot</button>
                </div>
            </div>
            
            <div class="llm-writing-assistant-messages">
                <div class="llm-message llm-message-assistant">
                    <div class="llm-message-content">
                        <p>Bonjour ! Je suis votre assistant d'écriture. Comment puis-je vous aider aujourd'hui ?</p>
                        <p>Utilisez les boutons ci-dessus pour changer mon mode :</p>
                        <ul>
                            <li><strong>Review</strong> : Pour obtenir des critiques constructives sur vos textes</li>
                            <li><strong>Character</strong> : Pour développer des personnages complexes et crédibles</li>
                            <li><strong>Plot</strong> : Pour améliorer l'intrigue de votre histoire</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <div class="llm-writing-assistant-input">
                <textarea placeholder="Écrivez votre message ici..."></textarea>
                <button class="llm-send-button">Envoyer</button>
            </div>
        </div>
        <?php
        return ob_get_clean();
    }

    /**
     * Endpoint AJAX pour le chat
     */
    public function ajax_chat() {
        // Vérifier le nonce
        check_ajax_referer('llm_writing_assistant_nonce', 'nonce');
        
        // Récupérer les données
        $context = isset($_POST['context']) ? sanitize_text_field($_POST['context']) : 'review';
        $message = isset($_POST['message']) ? sanitize_textarea_field($_POST['message']) : '';
        
        if (empty($message)) {
            wp_send_json_error(array('message' => 'Le message ne peut pas être vide.'));
            return;
        }
        
        // Appeler l'API
        $response = wp_remote_post($this->api_url . '/chat', array(
            'headers' => array(
                'Content-Type' => 'application/json',
            ),
            'body' => json_encode(array(
                'context' => $context,
                'message' => $message,
            )),
            'timeout' => 60,
        ));
        
        if (is_wp_error($response)) {
            wp_send_json_error(array('message' => 'Erreur de connexion à l\'API : ' . $response->get_error_message()));
            return;
        }
        
        $body = wp_remote_retrieve_body($response);
        $data = json_decode($body, true);
        
        if (isset($data['response'])) {
            wp_send_json_success(array('response' => $data['response']));
        } else {
            wp_send_json_error(array('message' => 'Réponse invalide de l\'API.'));
        }
    }
}

// Initialiser le plugin
$llm_writing_assistant = new LLM_Writing_Assistant();