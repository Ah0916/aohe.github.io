const topicButtons = document.querySelector('.topic-buttons');
if (topicButtons) {
  const buttons = [...topicButtons.querySelectorAll('button[data-topic]')];
  const works = [...document.querySelectorAll('.topic-result')];
  const count = document.querySelector('.topic-count');
  topicButtons.hidden = false;
  buttons.forEach(button => button.addEventListener('click', () => {
    const topic = button.dataset.topic;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    let visible = 0;
    works.forEach(work => {
      const show = topic === 'all' || work.dataset.topics.split(' ').includes(topic);
      work.hidden = !show;
      if (show) visible++;
    });
    count.textContent = `${visible} ${visible === 1 ? 'work' : 'works'}${topic === 'all' ? '' : ` · ${button.textContent}`}`;
  }));
}
