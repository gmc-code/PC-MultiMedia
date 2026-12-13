=================================
Example work: website portfolio
=================================

What does each level of the :doc:`web_11_portfolio_assessment` rubric look
like? Below are three versions of the **home page** of Sam's portfolio. Each one
is a live playground: look at the page, then open the **HTML**, **CSS** and
**JS** tabs to compare the code. Notes after each one explain its level.

.. note::

   These examples were **made for this course** to show the rubric levels. They
   are not real student work, and your teacher may swap them for real examples.
   A real portfolio has at least four linked pages. Only the home page is shown
   here.

.. tip::

   Read the notes for the level **above** where you think your site is now. They
   tell you exactly what to add.

----

Developing
----------

.. codeplayground:: Example: Developing home page
   :open: html
   :height: 360

   --- html ---
   <div style="background-color: blue; color: white; font-size: 30px;">Sam's website</div>
   <a href="index.html">home</a> <a href="animation.html">animation</a> <a href="design.html">design</a>
   <br><br>
   <b>About me</b>
   <br>
   I am in year 10. I like drawing and games.
   <br><br>
   <b>My work</b>
   <br>
   <img src="images/work1.svg" width="600">
   <img src="images/work2.svg" width="600">

   --- css ---
   body {
     font-family: "Times New Roman";
   }

**Why it is Developing**

* **HTML and structure:** the page works, but it is built from ``<div>``,
  ``<b>`` and ``<br>`` instead of semantic elements. There is no ``<h1>``, no
  ``<nav>`` and no ``<main>``. The images have **no alt text**.
* **CSS and responsive design:** most of the styling is written **inside** the
  HTML (``style="..."``), so it would have to be copied onto every page. The
  images are a fixed 600 px wide, so they spill off a phone screen. There is no
  media query.
* **Contrast:** white text on pure blue passes, but the links are the browser's
  default blue on white with no styling.
* **JavaScript:** none.

**To reach Proficient**

#. Use ``<header>``, ``<nav>``, ``<main>`` and ``<footer>``, with headings in
   order.
#. Give every image alt text.
#. Move all the styling into one external stylesheet, and use flexbox for the
   menu and the cards.
#. Make images flexible (``max-width: 100%``) and add a media query.
#. Add one JavaScript feature, such as a dark mode button.

----

Proficient
----------

.. codeplayground:: Example: Proficient home page
   :open: html
   :height: 480

   --- html ---
   <header>
     <h1>Sam Nguyen</h1>
     <nav>
       <a href="index.html">Home</a>
       <a href="animation.html">Animation</a>
       <a href="design.html">Design</a>
       <a href="about.html">About</a>
     </nav>
   </header>

   <main>
     <h2>My work</h2>
     <div class="cards">
       <div class="card">
         <img src="images/work1.svg" alt="Bouncing ball GIF">
         <h3>Bouncing ball</h3>
       </div>
       <div class="card">
         <img src="images/work2.svg" alt="Riverbend garden post">
         <h3>Riverbend post</h3>
       </div>
     </div>
     <button id="theme-button">Dark mode</button>
   </main>

   <footer>Made by Sam Nguyen, 2025</footer>

   --- css ---
   body {
     font-family: Arial, sans-serif;
     margin: 0;
   }

   header {
     display: flex;
     justify-content: space-between;
     align-items: center;
     padding: 10px 20px;
     background-color: #1d3557;
     color: white;
   }

   nav a {
     color: white;
     margin-left: 15px;
   }

   main {
     padding: 20px;
   }

   .cards {
     display: flex;
     gap: 20px;
   }

   .card img {
     max-width: 100%;
   }

   footer {
     padding: 20px;
     text-align: center;
   }

   .dark {
     background-color: #222;
     color: white;
   }

   @media (max-width: 600px) {
     header, .cards {
       flex-direction: column;
     }
   }

   --- js ---
   const themeButton = document.querySelector("#theme-button");

   function toggleTheme() {
     document.body.classList.toggle("dark");
   }

   themeButton.addEventListener("click", toggleTheme);

**Why it is Proficient**

* **HTML and structure:** semantic elements (``<header>``, ``<nav>``,
  ``<main>``, ``<footer>``), headings in order (h1, h2, h3), and alt text on
  every image.
* **CSS and responsive design:** one stylesheet with a flexbox header and
  cards, flexible images and a **media query** that stacks everything on a
  phone.
* **JavaScript:** one feature that works fully, using a **reusable function**
  (``toggleTheme``).

**To reach Advanced**

#. Save your colours as **CSS variables**, so the whole design (including dark
   mode) changes from one place.
#. Add **comments** that explain each part of the code, and check it with the
   W3C validator.
#. Add a visible **focus style**, so keyboard users can see where they are.
#. Add a second JavaScript feature, each in its own function.

----

Advanced
--------

.. codeplayground:: Example: Advanced home page
   :open: css
   :height: 560

   --- html ---
   <header>
     <h1>Sam Nguyen <span>Design</span></h1>
     <nav aria-label="Main">
       <a href="index.html" aria-current="page">Home</a>
       <a href="animation.html">Animation</a>
       <a href="design.html">Design</a>
       <a href="about.html">About</a>
     </nav>
     <button id="theme-button" aria-pressed="false">Dark mode</button>
   </header>

   <main>
     <section class="intro">
       <h2>Animation and design by a Year 10 student</h2>
       <p>I make looping GIFs and social media posts for local clubs.</p>
     </section>

     <section>
       <h2>Featured work</h2>
       <div class="cards">
         <article class="card">
           <img src="images/work1.svg" alt="Bouncing ball GIF with squash and stretch">
           <h3>Bouncing ball</h3>
           <p>My first GIF, using slow in and slow out.</p>
         </article>
         <article class="card">
           <img src="images/work2.svg" alt="Riverbend Garden volunteer post">
           <h3>Riverbend posts</h3>
           <p>A three-post campaign for a community garden.</p>
         </article>
         <article class="card">
           <img src="images/work3.svg" alt="Skate park opening banner">
           <h3>Skate park banner</h3>
           <p>A tweened banner for a skate park opening.</p>
         </article>
       </div>
       <button id="more-button" aria-expanded="false">Show how I made them</button>
       <p id="more-text" hidden>I planned each piece with a storyboard or thumbnail
       sketches, tested it with classmates, then improved it.</p>
     </section>
   </main>

   <footer>
     <p>Made by Sam Nguyen. Pictures are my own work.</p>
   </footer>

   --- css ---
   /* ---------- Colours (change the whole site here) ---------- */
   :root {
     --text: #1d3557;
     --background: #f1faee;
     --card: #ffffff;
     --accent: #c1121f;
     --on-accent: #ffffff;   /* text on top of the accent colour */
   }

   /* Dark mode swaps the colour variables */
   body.dark {
     --text: #f1faee;
     --background: #1b263b;
     --card: #24324a;
     --accent: #ff8fa3;
     --on-accent: #1b263b;
   }

   /* ---------- Page ---------- */
   * {
     box-sizing: border-box;
   }

   body {
     margin: 0;
     font-family: Arial, sans-serif;
     line-height: 1.6;
     color: var(--text);
     background-color: var(--background);
   }

   main {
     max-width: 1000px;
     margin: 0 auto;
     padding: 20px;
   }

   /* ---------- Header and menu ---------- */
   header {
     display: flex;
     flex-wrap: wrap;
     justify-content: space-between;
     align-items: center;
     gap: 10px;
     padding: 10px 20px;
     border-bottom: 4px solid var(--accent);
   }

   h1 span {
     color: var(--accent);
   }

   nav {
     display: flex;
     gap: 20px;
   }

   nav a {
     color: var(--text);
     font-weight: bold;
   }

   nav a[aria-current="page"] {
     text-decoration-thickness: 3px;
   }

   /* ---------- Cards ---------- */
   .cards {
     display: flex;
     flex-wrap: wrap;
     gap: 20px;
   }

   .card {
     flex: 1 1 220px;
     padding: 15px;
     border-radius: 12px;
     background-color: var(--card);
   }

   .card img {
     width: 100%;
     border-radius: 8px;
   }

   /* ---------- Buttons ---------- */
   button {
     padding: 10px 20px;
     border: none;
     border-radius: 30px;
     color: var(--on-accent);
     background-color: var(--accent);
     font: inherit;
     cursor: pointer;
   }

   /* Keyboard users can see where they are */
   a:focus-visible,
   button:focus-visible {
     outline: 3px solid var(--accent);
     outline-offset: 3px;
   }

   /* ---------- Phones ---------- */
   @media (max-width: 600px) {
     header {
       flex-direction: column;
       text-align: center;
     }
   }

   --- js ---
   // Feature 1: dark mode
   const themeButton = document.querySelector("#theme-button");

   function toggleTheme() {
     const isDark = document.body.classList.toggle("dark");
     themeButton.setAttribute("aria-pressed", isDark);
     themeButton.textContent = isDark ? "Light mode" : "Dark mode";
   }

   themeButton.addEventListener("click", toggleTheme);

   // Feature 2: show or hide the "how I made them" text
   const moreButton = document.querySelector("#more-button");
   const moreText = document.querySelector("#more-text");

   function toggleMore() {
     moreText.hidden = !moreText.hidden;
     moreButton.setAttribute("aria-expanded", !moreText.hidden);
   }

   moreButton.addEventListener("click", toggleMore);

**Why it is Advanced**

* **HTML and structure:** clean, semantic HTML (``<section>`` and ``<article>``
  as well), with alt text that says what each picture shows. The menu marks
  the current page.
* **CSS and responsive design:** **CSS variables** hold the colour scheme, so
  dark mode is just a second set of colours. Comments split the CSS into clear
  parts. The cards wrap by themselves, and a media query tidies the header on
  phones. Keyboard users get a visible **focus outline**.
* **JavaScript:** **two** features, each in its own **function**, with
  comments. The buttons also tell screen readers whether they are on or off
  (``aria-pressed`` and ``aria-expanded``).
* **Design:** a polished, original look. A red accent is used for the line
  under the header, the word "Design" and the buttons, so it repeats.

.. note::

   Every colour pair in the Advanced example was checked in **both** modes. In
   light mode the text is 11.56 : 1 and the buttons 6.22 : 1. In dark mode the
   text is 14.17 : 1 and the buttons 7.0 : 1. White text on the pink dark-mode
   buttons would only be 2.16 : 1, which is why the button text changes colour
   too (``--on-accent``).

----

Compare them
------------

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Look for
     - Developing
     - Proficient
     - Advanced
   * - HTML
     - ``<div>`` and ``<br>``; no alt text
     - Semantic elements; alt text
     - Semantic, clean, current page marked
   * - CSS
     - Styles inside the HTML; fixed sizes
     - One stylesheet; flexbox; media query
     - Variables, comments, focus styles
   * - On a phone
     - Images spill off the screen
     - Stacks in one column
     - Wraps and stacks neatly
   * - JavaScript
     - None
     - One feature in a function
     - Two features, each in a function
