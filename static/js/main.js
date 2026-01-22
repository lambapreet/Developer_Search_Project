
  let searchForm = document.getElementById('searchForm');
  let pageLinks = document.getElementsByClassName('pageLinks');

  if (searchForm) {
    for (let i = 0; i < pageLinks.length; i++) {
      pageLinks[i].addEventListener('click', function (e) {
        e.preventDefault();

        let page = pageLinks[i].dataset.page;

        searchForm.innerHTML += `<input value="${page}" name="page" hidden />`;

        searchForm.submit();
      });
    }
  }
