// Small browser enhancements; all game and counting logic runs in Flask.
document.addEventListener('DOMContentLoaded', () => {
  const guessInput = document.querySelector('#guess');
  if (guessInput) {
    guessInput.focus();
    guessInput.addEventListener('input', () => {
      if (guessInput.value.length > 3) guessInput.value = guessInput.value.slice(0, 3);
    });
  }

  const fileInput = document.querySelector('#file');
  const fileLabel = document.querySelector('#selected-file');
  const uploadZone = document.querySelector('.upload-zone');
  const showFile = (file) => {
    if (!file || !fileLabel) return;
    fileLabel.textContent = `Selected: ${file.name}`;
    fileLabel.hidden = false;
  };
  if (fileInput) fileInput.addEventListener('change', () => showFile(fileInput.files[0]));
  if (uploadZone) {
    ['dragenter', 'dragover'].forEach((name) => uploadZone.addEventListener(name, (event) => {
      event.preventDefault(); uploadZone.classList.add('dragging');
    }));
    ['dragleave', 'drop'].forEach((name) => uploadZone.addEventListener(name, (event) => {
      event.preventDefault(); uploadZone.classList.remove('dragging');
    }));
    uploadZone.addEventListener('drop', (event) => {
      const dropped = event.dataTransfer.files[0];
      if (!dropped) return;
      if (!dropped.name.toLowerCase().endsWith('.txt')) {
        window.alert('Please choose a .txt file.'); return;
      }
      const transfer = new DataTransfer(); transfer.items.add(dropped); fileInput.files = transfer.files; showFile(dropped);
    });
  }
});
