/**
 * LLM Writing Assistant - Script JavaScript
 */
(function($) {
    'use strict';

    // Variables globales
    let currentContext = 'review';
    let isWaitingForResponse = false;

    // Initialisation
    $(document).ready(function() {
        // Sélectionner les éléments du DOM
        const $container = $('.llm-writing-assistant');
        const $messagesContainer = $container.find('.llm-writing-assistant-messages');
        const $textarea = $container.find('textarea');
        const $sendButton = $container.find('.llm-send-button');
        const $modeButtons = $container.find('.llm-mode-button');

        // Gérer le changement de mode
        $modeButtons.on('click', function() {
            const newContext = $(this).data('context');
            
            // Ne rien faire si c'est déjà le mode actif
            if (newContext === currentContext) {
                return;
            }
            
            // Mettre à jour l'interface
            $modeButtons.removeClass('active');
            $(this).addClass('active');
            
            // Mettre à jour le contexte
            currentContext = newContext;
            
            // Ajouter un message système pour indiquer le changement de mode
            const modeMessages = {
                'review': "Mode <strong>Critique</strong> activé. Je vais vous aider à analyser et améliorer vos textes avec un regard critique et constructif.",
                'character': "Mode <strong>Développement de personnages</strong> activé. Je vais vous aider à créer des personnages complexes, crédibles et mémorables.",
                'plot': "Mode <strong>Conception d'intrigue</strong> activé. Je vais vous aider à structurer, développer et améliorer l'intrigue de votre histoire."
            };
            
            addMessage('assistant', modeMessages[currentContext]);
            
            // Faire défiler vers le bas
            scrollToBottom();
        });

        // Gérer l'envoi de message
        $sendButton.on('click', function() {
            sendMessage();
        });

        // Envoyer le message avec la touche Entrée (mais permettre Shift+Entrée pour les sauts de ligne)
        $textarea.on('keydown', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });

        // Fonction pour envoyer un message
        function sendMessage() {
            // Récupérer le message
            const message = $textarea.val().trim();
            
            // Ne rien faire si le message est vide ou si on attend déjà une réponse
            if (message === '' || isWaitingForResponse) {
                return;
            }
            
            // Ajouter le message de l'utilisateur à l'interface
            addMessage('user', message);
            
            // Vider le champ de texte
            $textarea.val('');
            
            // Afficher l'indicateur de chargement
            addLoadingIndicator();
            
            // Marquer qu'on attend une réponse
            isWaitingForResponse = true;
            $sendButton.prop('disabled', true);
            
            // Faire défiler vers le bas
            scrollToBottom();
            
            // Envoyer la requête AJAX
            $.ajax({
                url: llm_writing_assistant.ajax_url,
                type: 'POST',
                data: {
                    action: 'llm_chat',
                    nonce: llm_writing_assistant.nonce,
                    context: currentContext,
                    message: message
                },
                success: function(response) {
                    // Supprimer l'indicateur de chargement
                    removeLoadingIndicator();
                    
                    if (response.success && response.data.response) {
                        // Ajouter la réponse de l'assistant
                        addMessage('assistant', response.data.response);
                    } else {
                        // Afficher un message d'erreur
                        const errorMessage = response.data && response.data.message 
                            ? response.data.message 
                            : "Une erreur s'est produite. Veuillez réessayer.";
                        
                        addMessage('assistant', `<span style="color: #e74c3c;">Erreur: ${errorMessage}</span>`);
                    }
                    
                    // Faire défiler vers le bas
                    scrollToBottom();
                },
                error: function() {
                    // Supprimer l'indicateur de chargement
                    removeLoadingIndicator();
                    
                    // Afficher un message d'erreur
                    addMessage('assistant', `<span style="color: #e74c3c;">Erreur de connexion. Veuillez vérifier votre connexion internet et réessayer.</span>`);
                    
                    // Faire défiler vers le bas
                    scrollToBottom();
                },
                complete: function() {
                    // Marquer qu'on n'attend plus de réponse
                    isWaitingForResponse = false;
                    $sendButton.prop('disabled', false);
                }
            });
        }

        // Fonction pour ajouter un message à l'interface
        function addMessage(sender, content) {
            const $message = $(`
                <div class="llm-message llm-message-${sender}">
                    <div class="llm-message-content">
                        ${content}
                    </div>
                </div>
            `);
            
            $messagesContainer.append($message);
        }

        // Fonction pour ajouter l'indicateur de chargement
        function addLoadingIndicator() {
            const $loading = $(`
                <div class="llm-message llm-message-assistant" id="llm-loading-indicator">
                    <div class="llm-message-content llm-message-loading">
                        <div class="llm-loading-dot"></div>
                        <div class="llm-loading-dot"></div>
                        <div class="llm-loading-dot"></div>
                    </div>
                </div>
            `);
            
            $messagesContainer.append($loading);
        }

        // Fonction pour supprimer l'indicateur de chargement
        function removeLoadingIndicator() {
            $('#llm-loading-indicator').remove();
        }

        // Fonction pour faire défiler vers le bas
        function scrollToBottom() {
            $messagesContainer.scrollTop($messagesContainer[0].scrollHeight);
        }
    });

})(jQuery);