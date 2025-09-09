function previewFile() {
    var preview = document.getElementById('previewImage');
    var fileInput = document.getElementById('fileInput');

    if (window.FileReader) {
        var file = fileInput.files[0];
        var reader = new FileReader();
        reader.onloadend = function () {
            preview.src = reader.result;
        };

        reader.onerror = function (error) {
            console.error('Error reading the file:', error);
        };

        if (file) {
            reader.readAsDataURL(file);
        } else {
            preview.src = "{% static 'assets/materials/images/sample.png' %}";
        }
    } else {
        console.error('FileReader is not supported in this browser.');
        preview.src = "{% static 'assets/materials/images/sample.png' %}"
    }
}