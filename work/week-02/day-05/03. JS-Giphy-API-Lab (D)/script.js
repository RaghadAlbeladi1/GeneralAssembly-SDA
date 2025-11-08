const API_KEY = '2041494ca782403cb6055682a7943c75';
const RANDOM_URL   = `https://api.giphy.com/v1/gifs/random?api_key=${API_KEY}&rating=G`;
const TRENDING_URL = `https://api.giphy.com/v1/gifs/trending?api_key=${API_KEY}&rating=G`;
const SEARCH_BASE  = `https://api.giphy.com/v1/gifs/search?api_key=${API_KEY}&rating=G&q=`;

const randomBtn   = document.getElementById('getRandomGiphyButton');
const trendingBtn = document.getElementById('getTrendingGiphyButton');
const searchBtn   = document.getElementById('getSearchGiphyButton');

const imgEl    = document.getElementById('giphyImageTag');
const titleEl  = document.getElementById('giphyTitleDiv');
const gridEl   = document.getElementById('searchGifs');
const inputEl  = document.querySelector('input[name="user-input"]');

function clearSingle() {
  titleEl.textContent = '';
  imgEl.removeAttribute('src');
  imgEl.removeAttribute('alt');
}
function clearGrid() {
  gridEl.innerHTML = '';
}
function makeCard(url, title) {
  const card = document.createElement('div');
  card.style.cssText = `
    display:inline-block;width:180px;margin:6px;padding:8px;
    border:1px solid #ddd;border-radius:8px;vertical-align:top;
  `;
  const img = document.createElement('img');
  img.src = url; img.alt = title;
  img.style.cssText = 'width:100%;height:160px;object-fit:cover;border-radius:6px;';
  const cap = document.createElement('p');
  cap.textContent = title || 'Untitled';
  cap.style.margin = '6px 0 0';
  card.append(img, cap);
  return card;
}
function pickUrl(gif) {
  return gif.image_url
      || gif?.images?.downsized?.url
      || gif?.images?.original?.url
      || '';
}
function pickTitle(gif) {
  return gif.title || gif.slug || 'Untitled';
}

/************ PART 1: ************/
randomBtn.addEventListener('click', function () {
  clearGrid();

  axios.get(RANDOM_URL)
    .then(function (res) {
      const gif = res.data.data;
      const url = pickUrl(gif);
      const title = pickTitle(gif);

      if (url) {
        imgEl.setAttribute('src', url);
        imgEl.setAttribute('alt', title);
      }
      titleEl.textContent = title;
    })
    .catch(function (err) {
      console.log('Random error:', err);
    })
    .finally(function () {
      console.log('Random: done');
    });
});

/************ PART 2:************/
trendingBtn.addEventListener('click', function () {
  clearSingle();
  clearGrid();

  axios.get(TRENDING_URL)
    .then(function (res) {
      const list = res.data.data; 
      list.forEach(function (gif) {
        const url = pickUrl(gif);
        const title = pickTitle(gif);
        if (url) gridEl.appendChild(makeCard(url, title));
      });
    })
    .catch(function (err) {
      console.log('Trending error:', err);
    })
    .finally(function () {
      console.log('Trending: done');
    });
});

/************ PART 3:  ************/
searchBtn.addEventListener('click', function () {
  const q = (inputEl.value || '').trim();
  if (!q) return;

  clearSingle();
  clearGrid();

  const url = SEARCH_BASE + encodeURIComponent(q);

  axios.get(url)
    .then(function (res) {
      const list = res.data.data; 
      if (!list.length) {
        const msg = document.createElement('p');
        msg.textContent = 'لا توجد نتائج للبحث.';
        gridEl.appendChild(msg);
        return;
      }
      list.forEach(function (gif) {
        const url = pickUrl(gif);
        const title = pickTitle(gif);
        if (url) gridEl.appendChild(makeCard(url, title));
      });
    })
    .catch(function (err) {
      console.log('Search error:', err);
    })
    .finally(function () {
      console.log('Search: done');
    });
});

document.addEventListener('DOMContentLoaded', function () {
  randomBtn.click();
});
