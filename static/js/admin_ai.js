document.addEventListener('DOMContentLoaded', function () {
    const aiButton = document.querySelector('.ai-generate-btn');
    const textarea = document.querySelector('#id_admin_response');
    const messageBox = document.querySelector('#id_message');

    function getCSRFToken() {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'csrftoken') return value;
        }
        return '';
    }

    if (aiButton && textarea && messageBox) {
        aiButton.addEventListener('click', function () {
            const message = messageBox.value.trim();

            if (!message) {
                textarea.value = '⚠️ No message to process.';
                return;
            }

            textarea.value = '⏳ Generating AI response...';

            fetch('/generate-ai/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCSRFToken(),
                },
                body: JSON.stringify({ message })
            })
            .then(res => res.json())
            .then(data => {
                textarea.value = data.response || 'AI could not generate a reply.';
            })
            .catch(err => {
                textarea.value = '⚠️ Failed to generate response. Try again.';
                console.error(err);
            });
        });
    }
});
