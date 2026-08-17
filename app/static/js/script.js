/**
 * Smart Crop Disease Detection & Advisory System
 * Client-side script handling UI interaction, image preview, modal popups, and telemetry updates.
 */

function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'flex';
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// Close modal when clicking outside contents
window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
};

function fillDemoLogin() {
    openModal('loginModal');
    const emailField = document.getElementById('loginEmail');
    const passField = document.getElementById('loginPassword');
    if (emailField && passField) {
        emailField.value = 'farmer@smartcrop.com';
        passField.value = 'demo123';
    }
}

function handleFileSelect(input) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const previewContainer = document.getElementById('imagePreviewContainer');
            const previewImg = document.getElementById('imagePreview');
            const dropzoneText = document.getElementById('dropzoneText');

            if (previewImg && previewContainer) {
                previewImg.src = e.target.result;
                previewContainer.style.display = 'block';
                if (dropzoneText) {
                    dropzoneText.innerHTML = `Selected File: <strong>${input.files[0].name}</strong>`;
                }
            }
        };
        reader.readAsDataURL(input.files[0]);
    }
}

// Configure drag and drop features for leaf upload dropzone
document.addEventListener('DOMContentLoaded', () => {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');

    if (dropzone && fileInput) {
        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.style.borderColor = '#10b981';
                dropzone.style.background = 'rgba(16, 185, 129, 0.15)';
            }, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.style.borderColor = 'rgba(16, 185, 129, 0.4)';
                dropzone.style.background = 'rgba(0, 0, 0, 0.2)';
            }, false);
        });

        dropzone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files.length > 0) {
                fileInput.files = files;
                handleFileSelect(fileInput);
            }
        });
    }
});
