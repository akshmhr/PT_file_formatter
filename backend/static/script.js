document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const fileInfo = document.getElementById('fileInfo');
    const brandSelect = document.getElementById('brandSelect');
    const seasonGroup = document.getElementById('seasonGroup');
    const seasonInput = document.getElementById('seasonInput');
    const uploadForm = document.getElementById('uploadForm');
    const processBtn = document.getElementById('processBtn');
    const btnText = processBtn.querySelector('.btn-text');
    const btnIcon = processBtn.querySelector('.fa-wand-magic-sparkles');
    const loader = processBtn.querySelector('.loader');
    const statusMessage = document.getElementById('statusMessage');

    // Brand Selection Logic
    brandSelect.addEventListener('change', () => {
        const brand = brandSelect.value;
        if (brand === 'T-BASE' || brand === 'STRIDE') {
            seasonGroup.classList.remove('hidden');
            seasonInput.required = true;
        } else {
            seasonGroup.classList.add('hidden');
            seasonInput.required = false;
        }
    });

    // File Upload / Drag & Drop Logic
    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            updateFileInfo();
        }
    });

    fileInput.addEventListener('change', updateFileInfo);

    function updateFileInfo() {
        if (fileInput.files.length > 0) {
            fileInfo.textContent = `Selected: ${fileInput.files[0].name}`;
            fileInfo.style.display = 'block';
        } else {
            fileInfo.style.display = 'none';
        }
    }

    // Form Submission
    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const file = fileInput.files[0];
        const brand = brandSelect.value;

        if (!file) {
            showStatus('Please select a file.', 'error');
            return;
        }

        if (!brand) {
            showStatus('Please select a brand.', 'error');
            return;
        }

        const formData = new FormData();
        formData.append('file', file);
        formData.append('brand', brand);
        if (!seasonGroup.classList.contains('hidden')) {
            formData.append('season', seasonInput.value);
        }

        setLoading(true);

        try {
            const response = await fetch('/process', {
                method: 'POST',
                body: formData
            });

            if (response.ok) {
                // Determine filename from content-disposition or default
                const disposition = response.headers.get('Content-Disposition');
                let filename = 'processed_file.xlsx';
                if (disposition && disposition.indexOf('attachment') !== -1) {
                    const filenameRegex = /filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/;
                    const matches = filenameRegex.exec(disposition);
                    if (matches != null && matches[1]) {
                        filename = matches[1].replace(/['"]/g, '');
                    }
                }

                // Create blob and download link
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = filename;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                a.remove();

                showStatus('File processed successfully! Downloading...', 'success');
            } else {
                const errorData = await response.json();
                showStatus(errorData.error || ' an error occurred', 'error');
            }

        } catch (err) {
            console.error(err);
            showStatus('Network error or server issue.', 'error');
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        if (isLoading) {
            processBtn.disabled = true;
            btnText.style.display = 'none';
            btnIcon.style.display = 'none';
            loader.style.display = 'block';
            statusMessage.textContent = '';
        } else {
            processBtn.disabled = false;
            btnText.style.display = 'block';
            btnIcon.style.display = 'inline-block';
            loader.style.display = 'none';
        }
    }

    function showStatus(msg, type) {
        statusMessage.textContent = msg;
        statusMessage.className = 'status-message ' + type;
    }
});
