<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portfolio</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <section class="portfolio">
    <b><span>iT</span>Live</b>
    <h2>Portfolio</h2>
    <p>Failure will never overtake me if my determination to succeed is strong enough.</p>

    <div class="portfolio__grid">
      <div class="portfolio__item">
        <img src="img/1.jpg" alt="1" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
      <div class="portfolio__item">
        <img src="img/2.jpg" alt="2" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
      <div class="portfolio__item">
        <img src="img/3.jpg" alt="3" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
      <div class="portfolio__item">
        <img src="img/4.jpg" alt="4" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
      <div class="portfolio__item">
        <img src="img/5.jpg" alt="5" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
      <div class="portfolio__item">
        <img src="img/6.jpg" alt="6" class="portfolio__image">
        <div><a href="#">View</a></div>
      </div>
    </div>
  </section>
</body>
</html>

<!-- CSS -->


<!-- * { margin: 0; box-sizing: border-box; font-family: Arial, sans-serif; }
.portfolio { padding: 30px 10%; text-align: center; }
.portfolio b { font-size: 26px; }
.portfolio b span { color: red; }
.portfolio h2 { margin: 10px 0 6px; }
.portfolio p { color: #666; font-size: 13px; margin-bottom: 24px; }

.portfolio__grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.portfolio__item {
  position: relative;
  height: 200px;
  border-radius: 10px;
  overflow: hidden;
}

.portfolio__image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.portfolio__item div {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, .6);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: .3s;
}

.portfolio__item:hover div { opacity: 1; }

.portfolio__item a {
  color: #fff;
  text-decoration: none;
  border: 1px solid #fff;
  padding: 6px 14px;
  border-radius: 5px;
}

@media (max-width: 768px) {
  .portfolio__grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 450px) {
  .portfolio__grid { grid-template-columns: 1fr; }
} -->