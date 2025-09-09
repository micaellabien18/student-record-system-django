document.addEventListener('DOMContentLoaded', function() {
  setTimeout(function() {
    var alertElement = document.getElementById('autoDisappearAlert');
    if (alertElement) {
      alertElement.classList.add('fade');
      alertElement.classList.remove('show');

      setTimeout(function() {
        alertElement.remove();
      }, 2000);
    }
  }, 2000);
});
