const find = selector => document.querySelector(selector);
const query = find('input'), category = find('select');
function filter() {
  let count = 0;
  const terms = query.value.trim().toLowerCase().split(/\s+/);
  for(const row of document.querySelectorAll('.row')) {
    const text = (row.textContent+' '+row.dataset.text).toLowerCase();
    row.hidden = (category.value && row.querySelector('small').textContent !== category.value) || !terms.every(term=>text.includes(term));
    if(!row.hidden) count++;
  }
  find('output').textContent = count ? count+' article'+(count===1?'':'s') : 'No articles found. Try another keyword or reset the filters.';
}
query.oninput = category.onchange = window.onpageshow = filter;
find('button').onclick = () => {query.value=category.value='';filter();query.focus()};
filter();
