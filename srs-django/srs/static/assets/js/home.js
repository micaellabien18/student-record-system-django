$(document).ready(function () {
  $('.form-outline input').focusout(function () {
    if ($(this).val() === '') {
      $(this).siblings('label').removeClass('active');
    } else {
      $(this).siblings('label').addClass('active');
    }
});

  $('.form-outline input').focusout();
});