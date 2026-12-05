(function () {
  var input = document.getElementById('q');
  var chips = document.querySelectorAll('.chip');
  var cards = document.querySelectorAll('.card[data-search]');
  if (!input || !cards.length) return;
  var cat = 'all';
  function apply() {
    var term = input.value.trim().toLowerCase();
    cards.forEach(function (c) {
      var okText = !term || c.getAttribute('data-search').indexOf(term) !== -1;
      var okCat = cat === 'all' || c.getAttribute('data-cat') === cat;
      c.classList.toggle('hidden', !(okText && okCat));
    });
  }
  input.addEventListener('input', apply);
  chips.forEach(function (ch) {
    ch.addEventListener('click', function () {
      chips.forEach(function (o) { o.classList.remove('on'); });
      ch.classList.add('on');
      cat = ch.getAttribute('data-cat');
      apply();
    });
  });
})();
