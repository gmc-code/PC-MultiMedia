=====================
HTML tag reference
=====================

Use this page as a reference while you build. Each section has a **syntax
summary** table, then a worked example you can copy and change.

.. admonition:: Download the cheat sheet

   A two-page Word version of this page to print or keep beside you:
   :download:`HTML cheat sheet (Word) <cheat_sheets/html_cheat_sheet.docx>`

----

HTML syntax summary
-------------------

.. code-block:: html
   :class: no-copybutton

   <tagname attribute="value">content</tagname>     <!-- a normal element -->
   <tagname attribute="value">                      <!-- an empty (void) element -->
   <!-- a comment: the browser ignores it -->

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Part
     - Example
     - Rule
   * - Opening tag
     - ``<p>``
     - Tag name inside angle brackets
   * - Closing tag
     - ``</p>``
     - Same name with a slash ``/`` in front
   * - Element
     - ``<p>Hi</p>``
     - Opening tag + content + closing tag
   * - Empty element
     - ``<img>``, ``<br>``, ``<hr>``, ``<meta>``, ``<link>``, ``<input>``
     - No content and no closing tag
   * - Attribute
     - ``href="about.html"``
     - Goes **inside the opening tag**, written ``name="value"``
   * - Boolean attribute
     - ``required``, ``controls``
     - Just the name, no value needed
   * - Nesting
     - ``<p>I <em>love</em> it</p>``
     - Close the **inside** element first
   * - Comment
     - ``<!-- note -->``
     - Notes for people, not shown on the page

.. tip::

   Tag and attribute names are written in **lower case**. Always put attribute
   values in **double quotes**.

----

The page skeleton
-----------------

.. code-block:: html
   :linenos:

   <!DOCTYPE html>
   <html lang="en-AU">
     <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <meta name="description" content="Sam's multimedia portfolio: animation, design and web">
       <title>Sam's Portfolio | Home</title>
       <link rel="icon" href="images/favicon.png">
       <link rel="stylesheet" href="style.css">
       <script src="script.js" defer></script>
     </head>
     <body>
       <!-- everything you can see goes here -->
     </body>
   </html>

.. list-table:: Tags that go in the ``<head>``
   :header-rows: 1
   :widths: 70 30

   * - Tag
     - What it does
   * - ``<title>``
     - Text on the browser tab, in bookmarks and in search results
   * - ``<meta charset="UTF-8">``
     - Shows all letters, symbols and emoji correctly
   * - ``<meta name="viewport" ...>``
     - Makes the page fit phone screens
   * - ``<meta name="description" content="...">``
     - The short summary search engines show under your page title
   * - ``<link rel="stylesheet" href="style.css">``
     - Links a CSS file
   * - ``<link rel="icon" href="favicon.png">``
     - The small icon on the browser tab
   * - ``<style> ... </style>``
     - CSS written inside the page (an external file is usually better)
   * - ``<script src="script.js" defer></script>``
     - Links a JavaScript file. ``defer`` waits until the page has loaded.

----

Text
----

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Tag
     - Meaning
     - Shown as (by default)
   * - ``<h1>`` to ``<h6>``
     - Headings, level 1 (main) to 6
     - Large to small bold text
   * - ``<p>``
     - Paragraph
     - A block with space above and below
   * - ``<br>``
     - Line break (empty element)
     - Starts a new line
   * - ``<hr>``
     - A change of topic (empty element)
     - A horizontal line
   * - ``<strong>``
     - Important text
     - **Bold**
   * - ``<em>``
     - Emphasised (stressed) text
     - *Italics*
   * - ``<mark>``
     - Highlighted text
     - Yellow highlight
   * - ``<small>``
     - Side comments, fine print
     - Smaller text
   * - ``<sub>`` / ``<sup>``
     - Subscript / superscript
     - H\ :sub:`2`\ O and 10\ :sup:`3`
   * - ``<blockquote>``
     - A long quote from somewhere else
     - Indented block
   * - ``<q>``
     - A short quote inside a sentence
     - Adds quote marks
   * - ``<cite>``
     - The title of a work (book, film, song)
     - *Italics*
   * - ``<abbr title="...">``
     - An abbreviation; ``title`` gives the full words
     - Dotted underline, full words on hover
   * - ``<code>``
     - A short piece of code
     - ``Monospace font``
   * - ``<pre>``
     - Pre-formatted text: keeps spaces and line breaks
     - Monospace block
   * - ``<span>``
     - No meaning; a hook for CSS on part of a line
     - Nothing until you style it

Example
~~~~~~~

.. code-block:: html

   <h1>Water</h1>
   <p>The chemical formula for water is H<sub>2</sub>O.</p>
   <p>Water boils at 100 &deg;C at sea level. <mark>Remember this for the test!</mark></p>

   <h2>A famous quote</h2>
   <blockquote>
     <p>Water is the driving force of all nature.</p>
     <footer>Leonardo da Vinci</footer>
   </blockquote>

   <p>The <abbr title="Bureau of Meteorology">BoM</abbr> issues flood warnings.</p>
   <p>In the film <cite>Finding Nemo</cite>, Dory says <q>Just keep swimming</q>.</p>

   <p>To make a paragraph, type <code>&lt;p&gt;</code>.</p>

   <pre>
     *
    ***
   *****
   </pre>

   <p><small>&copy; 2026 Sam Nguyen. All rights reserved.</small></p>

.. codeplayground:: Try it: text
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <h1>Water</h1>
   <p>The chemical formula for water is H<sub>2</sub>O.</p>
   <p>Water boils at 100 &deg;C at sea level. <mark>Remember this for the test!</mark></p>

   <h2>A famous quote</h2>
   <blockquote>
     <p>Water is the driving force of all nature.</p>
     <footer>Leonardo da Vinci</footer>
   </blockquote>

   <p>The <abbr title="Bureau of Meteorology">BoM</abbr> issues flood warnings.</p>
   <p>In the film <cite>Finding Nemo</cite>, Dory says <q>Just keep swimming</q>.</p>

   <p>To make a paragraph, type <code>&lt;p&gt;</code>.</p>

   <pre>
     *
    ***
   *****
   </pre>

   <p><small>&copy; 2026 Sam Nguyen. All rights reserved.</small></p>

----

Semantic page layout
--------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Tag
     - Use for
   * - ``<header>``
     - Top of the page (or of an article): logo, site name, navigation
   * - ``<nav>``
     - A main group of navigation links
   * - ``<main>``
     - The main content. **One** per page.
   * - ``<section>``
     - A themed group of content with its own heading
   * - ``<article>``
     - Content that makes sense on its own: a blog post, a project, a news story
   * - ``<aside>``
     - Side content: related links, a fact box
   * - ``<footer>``
     - Bottom of the page: copyright, contact, social links
   * - ``<div>``
     - A box with **no meaning**. Use only when no semantic tag fits (often for
       CSS layout).
   * - ``<figure>`` + ``<figcaption>``
     - An image, chart or code example with a caption
   * - ``<details>`` + ``<summary>``
     - A box that opens and closes when clicked, without any JavaScript

Example
~~~~~~~

.. code-block:: html

   <body>
     <header>
       <img src="images/logo.png" alt="Sam Nguyen Design logo" width="60">
       <nav>
         <ul>
           <li><a href="index.html">Home</a></li>
           <li><a href="projects.html">Projects</a></li>
           <li><a href="contact.html">Contact</a></li>
         </ul>
       </nav>
     </header>

     <main>
       <section>
         <h1>My projects</h1>

         <article>
           <h2>Bouncing ball animation</h2>
           <figure>
             <img src="images/ball.gif" alt="A red ball squashing as it hits the floor">
             <figcaption>Made in Photoshop with 12 frames.</figcaption>
           </figure>
           <p>I used squash and stretch to make the ball feel bouncy.</p>
         </article>
       </section>

       <aside>
         <h2>Quick facts</h2>
         <p>I have been animating for two years.</p>
       </aside>

       <details>
         <summary>How long did this take?</summary>
         <p>About three lessons, including the planning.</p>
       </details>
     </main>

     <footer>
       <p>&copy; 2026 Sam Nguyen</p>
     </footer>
   </body>

.. codeplayground:: Try it: semantic page layout
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <body>
     <header>
       <img src="images/logo.svg" alt="Sam Nguyen Design logo" width="60">
       <nav>
         <ul>
           <li><a href="index.html">Home</a></li>
           <li><a href="projects.html">Projects</a></li>
           <li><a href="contact.html">Contact</a></li>
         </ul>
       </nav>
     </header>

     <main>
       <section>
         <h1>My projects</h1>

         <article>
           <h2>Bouncing ball animation</h2>
           <figure>
             <img src="images/work1.svg" alt="A red ball squashing as it hits the floor">
             <figcaption>Made in Photoshop with 12 frames.</figcaption>
           </figure>
           <p>I used squash and stretch to make the ball feel bouncy.</p>
         </article>
       </section>

       <aside>
         <h2>Quick facts</h2>
         <p>I have been animating for two years.</p>
       </aside>

       <details>
         <summary>How long did this take?</summary>
         <p>About three lessons, including the planning.</p>
       </details>
     </main>

     <footer>
       <p>&copy; 2026 Sam Nguyen</p>
     </footer>
   </body>

----

Lists
-----

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Tag or attribute
     - Use
   * - ``<ul>``
     - Unordered (bulleted) list
   * - ``<ol>``
     - Ordered (numbered) list
   * - ``<li>``
     - One list item. Goes inside ``<ul>`` or ``<ol>``.
   * - ``<ol type="A">``
     - Letters (``A``, ``a``), Roman numerals (``I``, ``i``) or numbers (``1``)
   * - ``<ol start="5">``
     - Start counting at 5
   * - ``<ol reversed>``
     - Count down (great for a Top 10)
   * - ``<dl>``, ``<dt>``, ``<dd>``
     - Description list: a term (``dt``) and its description (``dd``). Good for
       glossaries.

Example
~~~~~~~

.. code-block:: html

   <h2>Top 3 animation films</h2>
   <ol reversed>
     <li>Toy Story</li>
     <li>Spirited Away</li>
     <li>Coraline</li>
   </ol>

   <h2>Packing list</h2>
   <ul>
     <li>Laptop
       <ul>
         <li>Charger</li>
         <li>Mouse</li>
       </ul>
     </li>
     <li>Sketchbook</li>
   </ul>

   <h2>Glossary</h2>
   <dl>
     <dt>Frame</dt>
     <dd>One still picture in an animation.</dd>
     <dt>Tween</dt>
     <dd>The in-between frames that make movement smooth.</dd>
   </dl>

.. codeplayground:: Try it: lists
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <h2>Top 3 animation films</h2>
   <ol reversed>
     <li>Toy Story</li>
     <li>Spirited Away</li>
     <li>Coraline</li>
   </ol>

   <h2>Packing list</h2>
   <ul>
     <li>Laptop
       <ul>
         <li>Charger</li>
         <li>Mouse</li>
       </ul>
     </li>
     <li>Sketchbook</li>
   </ul>

   <h2>Glossary</h2>
   <dl>
     <dt>Frame</dt>
     <dd>One still picture in an animation.</dd>
     <dt>Tween</dt>
     <dd>The in-between frames that make movement smooth.</dd>
   </dl>

----

Links
-----

.. list-table::
   :header-rows: 1
   :widths: 55 45

   * - Code
     - Link goes to
   * - ``<a href="about.html">About</a>``
     - A page in the same folder (relative path)
   * - ``<a href="projects/gif.html">GIF</a>``
     - A page in a sub-folder
   * - ``<a href="../index.html">Home</a>``
     - A page one folder **up**
   * - ``<a href="https://www.abc.net.au">ABC</a>``
     - Another website (absolute URL)
   * - ``<a href="#contact">Contact</a>``
     - The element with ``id="contact"`` on the same page
   * - ``<a href="about.html#team">Team</a>``
     - A part of another page
   * - ``<a href="mailto:hi@example.com">Email</a>``
     - Opens an email
   * - ``<a href="tel:0390000000">Call</a>``
     - Phones a number (on a phone)
   * - ``<a href="files/poster.pdf" download>Poster</a>``
     - Downloads the file instead of opening it
   * - ``target="_blank"``
     - Add to open the link in a new tab
   * - ``title="..."``
     - Extra information that shows on hover

Example
~~~~~~~

.. code-block:: html

   <nav>
     <a href="#top">Back to top</a> |
     <a href="gallery.html">Gallery</a> |
     <a href="https://www.nfsa.gov.au" target="_blank">National Film and Sound Archive</a>
   </nav>

   <p>Download my <a href="files/storyboard.pdf" download>storyboard (PDF, 2 MB)</a>.</p>

   <!-- A clickable picture: put the img inside the a -->
   <a href="gallery.html">
     <img src="images/thumb.jpg" alt="Open the gallery of my GIF animations">
   </a>

.. codeplayground:: Try it: links
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <nav>
     <a href="#top">Back to top</a> |
     <a href="gallery.html">Gallery</a> |
     <a href="https://www.nfsa.gov.au" target="_blank">National Film and Sound Archive</a>
   </nav>

   <p>Download my <a href="files/storyboard.pdf" download>storyboard (PDF, 2 MB)</a>.</p>

   <!-- A clickable picture: put the img inside the a -->
   <a href="gallery.html">
     <img src="images/work1.svg" alt="Open the gallery of my GIF animations">
   </a>

----

Images and media
----------------

.. list-table::
   :header-rows: 1
   :widths: 60 40

   * - Code
     - What it does
   * - ``<img src="..." alt="...">``
     - An image. ``src`` is the file, ``alt`` describes it.
   * - ``width="400" height="300"``
     - Size in pixels. Stops the page jumping as images load.
   * - ``loading="lazy"``
     - Only loads the image when the user scrolls near it
   * - ``<video src="..." controls>``
     - A video with play, pause and volume buttons
   * - ``poster="cover.jpg"``
     - The picture shown before a video plays
   * - ``autoplay muted loop``
     - Plays straight away, silently, over and over (use carefully)
   * - ``<source src="..." type="...">``
     - Gives the browser a choice of file formats
   * - ``<track src="..." kind="captions">``
     - A captions file (``.vtt``) for a video
   * - ``<audio src="..." controls>``
     - A sound file with controls
   * - ``<iframe src="...">``
     - Embeds another page, such as a YouTube video or Google Map

Example
~~~~~~~

.. code-block:: html

   <img src="images/reef.jpg" alt="Clownfish swimming through a sea anemone"
        width="800" height="533" loading="lazy">

   <video controls width="640" poster="images/anim_cover.jpg">
     <source src="media/my_animation.webm" type="video/webm">
     <source src="media/my_animation.mp4" type="video/mp4">
     <track src="media/captions.vtt" kind="captions" srclang="en" label="English">
     Your browser cannot play this video.
   </video>

   <audio controls>
     <source src="media/theme.mp3" type="audio/mpeg">
   </audio>

   <iframe width="560" height="315"
           src="https://www.youtube.com/embed/VIDEO_ID"
           title="How stop motion animation works"
           allowfullscreen></iframe>

The text inside ``<video>`` only shows if the browser cannot play any of the
files.

----

Tables
------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Tag or attribute
     - Use
   * - ``<table>``
     - The whole table
   * - ``<caption>``
     - The title of the table
   * - ``<thead>``, ``<tbody>``, ``<tfoot>``
     - Heading rows, body rows, footer row (such as totals)
   * - ``<tr>``
     - A table row
   * - ``<th>``
     - A heading cell
   * - ``<td>``
     - A data cell
   * - ``scope="col"`` / ``scope="row"``
     - Tells screen readers if a heading is for a column or a row
   * - ``colspan="2"``
     - The cell stretches across 2 columns
   * - ``rowspan="2"``
     - The cell stretches down 2 rows

Example
~~~~~~~

.. code-block:: html

   <table>
     <caption>Project marks</caption>
     <thead>
       <tr>
         <th scope="col">Project</th>
         <th scope="col">Term 1</th>
         <th scope="col">Term 2</th>
       </tr>
     </thead>
     <tbody>
       <tr>
         <th scope="row">Animation</th>
         <td>18</td>
         <td>19</td>
       </tr>
       <tr>
         <th scope="row">Poster</th>
         <td colspan="2">Not yet marked</td>
       </tr>
     </tbody>
     <tfoot>
       <tr>
         <th scope="row">Total</th>
         <td>18</td>
         <td>19</td>
       </tr>
     </tfoot>
   </table>

.. codeplayground:: Try it: tables
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <table>
     <caption>Project marks</caption>
     <thead>
       <tr>
         <th scope="col">Project</th>
         <th scope="col">Term 1</th>
         <th scope="col">Term 2</th>
       </tr>
     </thead>
     <tbody>
       <tr>
         <th scope="row">Animation</th>
         <td>18</td>
         <td>19</td>
       </tr>
       <tr>
         <th scope="row">Poster</th>
         <td colspan="2">Not yet marked</td>
       </tr>
     </tbody>
     <tfoot>
       <tr>
         <th scope="row">Total</th>
         <td>18</td>
         <td>19</td>
       </tr>
     </tfoot>
   </table>

----

Forms
-----

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Code
     - What it makes
   * - ``<form>``
     - Wraps all the form controls
   * - ``<label for="id">``
     - The text for a control. ``for`` matches the control's ``id``.
   * - ``<input type="text">``
     - A one-line text box
   * - ``type="email"``, ``"password"``, ``"number"``, ``"tel"``, ``"url"``
     - Text boxes that check or hide what is typed
   * - ``type="date"``, ``"color"``, ``"range"``, ``"file"``
     - A date picker, colour picker, slider, file chooser
   * - ``type="checkbox"``
     - Tick boxes: choose **any number**
   * - ``type="radio"``
     - Round buttons: choose **one**. Give them the same ``name``.
   * - ``<select>`` + ``<option>``
     - A drop-down list
   * - ``<textarea rows="4">``
     - A text box with several lines
   * - ``<button type="submit">``
     - A button that sends the form
   * - ``<fieldset>`` + ``<legend>``
     - Groups related controls with a heading
   * - ``placeholder="..."``
     - Grey hint text inside the box (not a replacement for a label)
   * - ``required``
     - The box cannot be left empty
   * - ``min``, ``max``, ``step``
     - Limits for numbers, dates and sliders

Example
~~~~~~~

.. code-block:: html

   <form>
     <label for="name">Name</label>
     <input type="text" id="name" name="name" required>

     <label for="email">Email</label>
     <input type="email" id="email" name="email" placeholder="sam@example.com">

     <label for="year">Year level</label>
     <select id="year" name="year">
       <option>Year 9</option>
       <option selected>Year 10</option>
       <option>Year 11</option>
     </select>

     <fieldset>
       <legend>Favourite unit</legend>
       <input type="radio" id="anim" name="unit" value="animation">
       <label for="anim">Animation</label>
       <input type="radio" id="gd" name="unit" value="design">
       <label for="gd">Graphic design</label>
       <input type="radio" id="web" name="unit" value="web">
       <label for="web">Web design</label>
     </fieldset>

     <label for="rating">Rate this course (1 to 10)</label>
     <input type="range" id="rating" name="rating" min="1" max="10">

     <input type="checkbox" id="news" name="news">
     <label for="news">Send me the newsletter</label>

     <label for="msg">Message</label>
     <textarea id="msg" name="msg" rows="4"></textarea>

     <button type="submit">Send</button>
   </form>

.. codeplayground:: Try it: forms
   :open: html
   :height: 360

   --- task ---
   Change the content or add your own lines, and watch the preview change.

   --- html ---
   <form>
     <label for="name">Name</label>
     <input type="text" id="name" name="name" required>

     <label for="email">Email</label>
     <input type="email" id="email" name="email" placeholder="sam@example.com">

     <label for="year">Year level</label>
     <select id="year" name="year">
       <option>Year 9</option>
       <option selected>Year 10</option>
       <option>Year 11</option>
     </select>

     <fieldset>
       <legend>Favourite unit</legend>
       <input type="radio" id="anim" name="unit" value="animation">
       <label for="anim">Animation</label>
       <input type="radio" id="gd" name="unit" value="design">
       <label for="gd">Graphic design</label>
       <input type="radio" id="web" name="unit" value="web">
       <label for="web">Web design</label>
     </fieldset>

     <label for="rating">Rate this course (1 to 10)</label>
     <input type="range" id="rating" name="rating" min="1" max="10">

     <input type="checkbox" id="news" name="news">
     <label for="news">Send me the newsletter</label>

     <label for="msg">Message</label>
     <textarea id="msg" name="msg" rows="4"></textarea>

     <button type="submit">Send</button>
   </form>

----

Attributes you can use on any element
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Attribute
     - Use
     - Example
   * - ``id``
     - A unique name for **one** element (for CSS, links and JavaScript)
     - ``<section id="contact">``
   * - ``class``
     - A group name for CSS. One element can have several, separated by spaces.
     - ``<div class="card featured">``
   * - ``style``
     - CSS written straight on the element (avoid; use a stylesheet)
     - ``<p style="color: red;">``
   * - ``title``
     - Extra information shown on hover
     - ``<abbr title="World Wide Web">WWW</abbr>``
   * - ``lang``
     - The language of the content
     - ``<p lang="fr">Bonjour</p>``
   * - ``hidden``
     - Hides the element
     - ``<p hidden>Secret</p>``

----

Special characters (entities)
-----------------------------

Some characters have a special meaning in HTML, or are hard to type. Write them
as **entities**: they start with ``&`` and end with ``;``.

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Entity
     - Shows
     - When to use
   * - ``&lt;`` and ``&gt;``
     - < and >
     - To show a tag on the page without the browser reading it as code
   * - ``&amp;``
     - &
     - An ampersand
   * - ``&copy;``
     - ©
     - Copyright notices
   * - ``&nbsp;``
     - (a space)
     - A space that never breaks onto a new line, as in ``10&nbsp;km``
   * - ``&deg;``
     - °
     - Temperatures and angles
   * - ``&mdash;``
     - —
     - A long dash

----

Check your understanding
------------------------

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      Which tag makes text **highlighted** like a highlighter pen?

      [x] ``<mark>`` | Yes.
      [ ] ``<strong>`` | That makes text important (bold).
      [ ] ``<em>`` | That adds emphasis (italics).
      [ ] ``<span>`` | A span does nothing until you style it.

   .. multichoice::

      Which code writes CO₂ correctly?

      [x] ``CO<sub>2</sub>`` | Yes. Subscript drops the 2 below the line.
      [ ] ``CO<sup>2</sup>`` | Superscript raises the 2, like a power.
      [ ] ``CO<small>2</small>`` | Smaller, but not lowered.
      [ ] ``CO_2`` | Shows the underscore on the page.

   .. multichoice::

      Which element makes a box that opens and closes without any JavaScript?

      [x] ``<details>`` with a ``<summary>`` | Yes.
      [ ] ``<aside>`` | That is side content.
      [ ] ``<div hidden>`` | That is always hidden.
      [ ] ``<section>`` | That groups content.

   .. multichoice::

      Three radio buttons should let the user choose only **one**. What must they share?

      [x] The same ``name`` | Yes.
      [ ] The same ``id`` | Each id must be unique.
      [ ] The same ``label`` | Each needs its own label.
      [ ] The same ``value`` | Each needs a different value.

   .. multichoice::

      A table cell must stretch across two columns. Which attribute?

      [x] ``colspan="2"`` | Yes.
      [ ] ``rowspan="2"`` | That stretches down two rows.
      [ ] ``width="2"`` | Not how cells are joined.
      [ ] ``span="2"`` | Not used on cells.

   .. multichoice::

      How do you show the text ``<p>`` on a page without the browser treating it as a tag?

      [x] ``&lt;p&gt;`` | Yes. Entities for the angle brackets.
      [ ] ``<<p>>`` | The browser still reads a tag.
      [ ] ``"<p>"`` | Quotes do not stop it.
      [ ] ``<!-- <p> -->`` | That hides it in a comment.
