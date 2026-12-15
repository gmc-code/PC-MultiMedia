=================
CSS reference
=================

Use this page as a reference while you style your pages. Each section has a
**syntax summary** table, then worked examples you can copy and change.

.. admonition:: Download the cheat sheets

   Word versions of this page to print or keep beside you:

   * :download:`CSS cheat sheet: selectors, colours, text and boxes (Word) <cheat_sheets/css_cheat_sheet.docx>`
   * :download:`CSS layout cheat sheet: flexbox, grid, responsive and animation (Word) <cheat_sheets/css_layout_cheat_sheet.docx>`

.. important::

   CSS uses **American spelling**: ``color``, ``center``, ``gray``. Keep using
   Australian spelling (colour, centre) in your page **content**.

----

CSS syntax summary
------------------

.. code-block:: css
   :class: no-copybutton

   selector {
     property: value;
     property: value;
   }

   /* a comment: the browser ignores it */

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Part
     - Example
     - Rule
   * - Selector
     - ``h1``, ``.card``, ``#logo``
     - Chooses **which** elements to style
   * - Declaration block
     - ``{ ... }``
     - All the declarations go inside curly braces
   * - Declaration
     - ``color: navy;``
     - A property, a colon, a value and a semicolon
   * - Property
     - ``color``
     - **What** to change
   * - Value
     - ``navy``
     - **How** to change it
   * - Comment
     - ``/* note */``
     - Notes for people. HTML comments ``<!-- -->`` do not work in CSS.

Three places to put CSS
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: html

   <!-- 1. External stylesheet (best: one file styles every page) -->
   <link rel="stylesheet" href="style.css">

   <!-- 2. Internal: a <style> element in the <head> (styles this page only) -->
   <style>
     h1 { color: navy; }
   </style>

   <!-- 3. Inline: a style attribute (styles one element; avoid) -->
   <p style="color: red;">Warning!</p>

----

Selectors
---------

.. list-table::
   :header-rows: 1
   :widths: 25 25 50

   * - Selector
     - Example
     - Selects
   * - Universal
     - ``*``
     - Every element
   * - Element (type)
     - ``p``
     - Every ``<p>``
   * - Class
     - ``.card``
     - Every element with ``class="card"``
   * - Id
     - ``#logo``
     - The one element with ``id="logo"``
   * - Group
     - ``h1, h2, h3``
     - All of them (comma = "and also")
   * - Descendant
     - ``nav a``
     - Every ``<a>`` anywhere inside a ``<nav>`` (space)
   * - Child
     - ``ul > li``
     - ``<li>`` directly inside a ``<ul>`` only
   * - Next sibling
     - ``h2 + p``
     - The ``<p>`` straight after an ``<h2>``
   * - Element with class
     - ``p.intro``
     - ``<p>`` elements that also have ``class="intro"`` (no space)
   * - Attribute
     - ``input[type="email"]``
     - Elements with that attribute value
   * - Hover
     - ``a:hover``
     - When the mouse is over it
   * - Focus
     - ``input:focus``
     - When it is selected with a click or the Tab key
   * - Active
     - ``button:active``
     - While it is being clicked
   * - Visited
     - ``a:visited``
     - Links the user has already opened
   * - First / last child
     - ``li:first-child``, ``li:last-child``
     - The first or last item in its parent
   * - Every other
     - ``tr:nth-child(even)``
     - Even rows (also ``odd``, or a number such as ``3``)
   * - Before / after
     - ``h2::before``
     - Adds content before or after an element (needs ``content``)

Examples
~~~~~~~~

.. code-block:: css

   /* Remove default spacing from everything */
   * {
     margin: 0;
     padding: 0;
     box-sizing: border-box;
   }

   /* Only links inside the navigation */
   nav a {
     color: white;
     text-decoration: none;
   }

   /* Highlight the menu link under the mouse or keyboard */
   nav a:hover,
   nav a:focus {
     text-decoration: underline;
   }

   /* The first paragraph after each heading is larger */
   h2 + p {
     font-size: 1.2rem;
   }

   /* Stripy table rows */
   tr:nth-child(even) {
     background-color: #f2f2f2;
   }

   /* Glowing border on the text box being typed in */
   input:focus {
     outline: 3px solid #2e7d32;
   }

   /* A star before every h2 */
   h2::before {
     content: "★ ";
     color: gold;
   }

----

The cascade and specificity
---------------------------

When two rules set the same property on the same element, the browser decides
which one wins:

#. **Specificity**: the more specific selector wins.

   .. list-table::
      :header-rows: 1
      :widths: 40 60

      * - Selector type
        - Strength
      * - Inline ``style="..."``
        - Strongest
      * - Id ``#logo``
        - Strong
      * - Class ``.card``, pseudo-class ``:hover``, attribute ``[type]``
        - Medium
      * - Element ``p``, pseudo-element ``::before``
        - Weak

#. **Order**: if they are equally specific, the rule written **later** wins.

#. **Inheritance**: some properties, such as ``color`` and ``font-family``, pass
   down from a parent to the elements inside it. Others, such as ``border`` and
   ``padding``, do not.

.. code-block:: css
   :class: no-copybutton

   p        { color: black; }   /* weakest */
   .intro   { color: green; }   /* beats p */
   #welcome { color: purple; }  /* beats .intro */

   /* <p id="welcome" class="intro"> ends up purple */

.. warning::

   ``!important`` (as in ``color: red !important;``) beats everything. Avoid it.
   It makes your CSS hard to fix later.

----

Colours
-------

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Format
     - Example
     - Notes
   * - Name
     - ``tomato``, ``navy``, ``white``
     - About 140 names. Quick but limited.
   * - Hex
     - ``#ff6347``
     - Red, green, blue as pairs from ``00`` to ``ff``
   * - Short hex
     - ``#f63``
     - Same as ``#ff6633``
   * - RGB
     - ``rgb(255, 99, 71)``
     - Red, green, blue from 0 to 255
   * - RGB with alpha
     - ``rgb(0 0 0 / 50%)``
     - The last number is transparency (also written ``rgba(0, 0, 0, 0.5)``)
   * - HSL
     - ``hsl(9, 100%, 64%)``
     - Hue (0 to 360 on the colour wheel), saturation, lightness
   * - Transparent
     - ``transparent``
     - Fully see-through

Colour variables
~~~~~~~~~~~~~~~~

Save your colour scheme once at the top of your CSS, then use it everywhere.
Change one line to re-colour the whole site.

.. code-block:: css

   :root {
     --brand: #2e7d32;
     --accent: #f9c80e;
     --text: #222222;
     --background: #fffdf7;
   }

   body {
     color: var(--text);
     background-color: var(--background);
   }

   h1, h2 {
     color: var(--brand);
   }

   .button {
     background-color: var(--accent);
   }

.. codeplayground:: Try it: colour variables
   :open: css
   :height: 260

   --- task ---
   Change --brand to another hex code. Every heading changes at once.

   --- html ---
   <h1>Riverbend Garden</h1>
   <p>Spring Planting Day is on Saturday. Everyone is welcome.</p>
   <a class="button" href="#">Find out more</a>

   --- css ---
   :root {
     --brand: #2e7d32;
     --accent: #f9c80e;
     --text: #222222;
     --background: #fffdf7;
   }

   body {
     font-family: Arial, sans-serif;
     color: var(--text);
     background-color: var(--background);
   }

   h1, h2 {
     color: var(--brand);
   }

   .button {
     display: inline-block;
     padding: 10px 20px;
     color: var(--text);
     text-decoration: none;
     border-radius: 20px;
     background-color: var(--accent);
   }

----

Units
-----

.. list-table::
   :header-rows: 1
   :widths: 15 50 35

   * - Unit
     - Meaning
     - Good for
   * - ``px``
     - Pixels (fixed)
     - Borders, small gaps
   * - ``%``
     - Percentage of the parent box
     - Widths
   * - ``rem``
     - Times the base font size of the page (usually 16 px)
     - Font sizes, padding, margins
   * - ``em``
     - Times the font size of **this** element
     - Spacing that grows with the text
   * - ``vw`` / ``vh``
     - 1% of the window width / height
     - Full-screen sections: ``height: 100vh``
   * - ``fr``
     - One share of the free space (grid only)
     - Grid columns

----

Text and fonts
--------------

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Property
     - Example values
     - Effect
   * - ``font-family``
     - ``"Nunito", Arial, sans-serif``
     - The typeface: first choice, back-ups, then a generic family
   * - ``font-size``
     - ``18px``, ``1.5rem``
     - Text size
   * - ``font-weight``
     - ``normal``, ``bold``, ``300``, ``700``
     - Thickness (100 thin to 900 black)
   * - ``font-style``
     - ``normal``, ``italic``
     - Italics
   * - ``line-height``
     - ``1.6``
     - Space between lines (leading). 1.4 to 1.8 is easy to read.
   * - ``text-align``
     - ``left``, ``center``, ``right``, ``justify``
     - Alignment
   * - ``text-decoration``
     - ``none``, ``underline``
     - Lines on text. ``none`` removes link underlines.
   * - ``text-transform``
     - ``uppercase``, ``lowercase``, ``capitalize``
     - Changes letter case
   * - ``letter-spacing``
     - ``2px``
     - Space between letters (tracking)
   * - ``text-shadow``
     - ``2px 2px 4px black``
     - Across, down, blur, colour
   * - ``color``
     - ``#222``
     - Text colour

Example: a heading style
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   /* In the <head>, above your stylesheet:
      <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Nunito&display=swap" rel="stylesheet"> */

   body {
     font-family: "Nunito", Arial, sans-serif;
     font-size: 1.1rem;
     line-height: 1.6;
     color: #222;
   }

   h1 {
     font-family: "Bebas Neue", Impact, sans-serif;
     font-size: 4rem;
     letter-spacing: 3px;
     text-align: center;
     color: #ffffff;
     text-shadow: 3px 3px 0 #2e7d32;
   }

.. codeplayground:: Try it: a heading style
   :open: css
   :height: 280

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Nunito&display=swap" rel="stylesheet">

   <h1>Summer Fest</h1>
   <p>Three days of music, food and art by the beach. Bring a hat, a water bottle
   and a friend.</p>

   --- css ---
   body {
     font-family: "Nunito", Arial, sans-serif;
     font-size: 1.1rem;
     line-height: 1.6;
     color: #222;
   }

   h1 {
     font-family: "Bebas Neue", Impact, sans-serif;
     font-size: 4rem;
     letter-spacing: 3px;
     text-align: center;
     color: #ffffff;
     text-shadow: 3px 3px 0 #2e7d32;
   }

----

Backgrounds
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 40 30

   * - Property
     - Example values
     - Effect
   * - ``background-color``
     - ``#fff8e7``
     - A solid colour
   * - ``background-image``
     - ``url("images/beach.jpg")``
     - A picture
   * - ``background-size``
     - ``cover``, ``contain``, ``200px``
     - ``cover`` fills the box (may crop); ``contain`` shows it all
   * - ``background-position``
     - ``center``, ``top right``
     - Where the picture sits
   * - ``background-repeat``
     - ``no-repeat``, ``repeat``
     - Tile the picture or not
   * - ``background-image``
     - ``linear-gradient(to right, #ff7e5f, #feb47b)``
     - A gradient between colours
   * - ``opacity``
     - ``0.5``
     - Makes the whole element see-through (0 to 1)

Example: a hero banner
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .hero {
     height: 60vh;
     /* a dark see-through layer on top of the photo so white text is readable */
     background-image:
       linear-gradient(rgb(0 0 0 / 50%), rgb(0 0 0 / 50%)),
       url("images/beach.jpg");
     background-size: cover;
     background-position: center;
     color: white;
     display: flex;
     align-items: center;
     justify-content: center;
   }

.. codeplayground:: Try it: a hero banner
   :open: css
   :height: 300

   --- task ---
   Change 50% to 20% in both places. Is the white text still easy to read?

   --- html ---
   <section class="hero">
     <h1>Welcome to the beach</h1>
   </section>

   --- css ---
   body {
     margin: 0;
     font-family: Arial, sans-serif;
   }

   .hero {
     height: 60vh;
     /* a dark see-through layer on top of the photo so white text is readable */
     background-image:
       linear-gradient(rgb(0 0 0 / 50%), rgb(0 0 0 / 50%)),
       url("images/photo.svg");
     background-size: cover;
     background-position: center;
     color: white;
     display: flex;
     align-items: center;
     justify-content: center;
   }

----

The box model
-------------

Every element is a box: **content**, then **padding**, then **border**, then
**margin**.

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Property
     - Example values
     - Effect
   * - ``width`` / ``height``
     - ``300px``, ``50%``, ``auto``
     - Size of the box
   * - ``max-width``
     - ``1000px``
     - Never wider than this (great for page wrappers)
   * - ``padding``
     - ``20px``
     - Space **inside** the border
   * - ``margin``
     - ``20px``, ``0 auto``
     - Space **outside** the border. ``0 auto`` centres a block.
   * - ``border``
     - ``2px solid #333``
     - Width, style (``solid``, ``dashed``, ``dotted``), colour
   * - ``border-radius``
     - ``10px``, ``50%``
     - Rounded corners. ``50%`` on a square makes a circle.
   * - ``box-shadow``
     - ``0 4px 10px rgb(0 0 0 / 20%)``
     - Across, down, blur, colour
   * - ``box-sizing``
     - ``border-box``
     - Width includes padding and border (much easier)

Shorthand: one to four values
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``padding`` and ``margin`` go **clockwise from the top**: top, right, bottom,
left.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Code
     - Means
   * - ``padding: 10px;``
     - All four sides 10 px
   * - ``padding: 10px 20px;``
     - Top and bottom 10 px, left and right 20 px
   * - ``padding: 10px 20px 30px;``
     - Top 10, left and right 20, bottom 30
   * - ``padding: 10px 20px 30px 40px;``
     - Top 10, right 20, bottom 30, left 40
   * - ``padding-top: 10px;``
     - One side only (also ``-right``, ``-bottom``, ``-left``)

Example: a card
~~~~~~~~~~~~~~~

.. code-block:: css

   .card {
     width: 280px;
     padding: 20px;
     margin: 15px;
     background-color: white;
     border: 1px solid #ddd;
     border-radius: 12px;
     box-shadow: 0 4px 10px rgb(0 0 0 / 15%);
   }

   .card img {
     width: 100%;
     border-radius: 8px;
   }

   .avatar {
     width: 120px;
     height: 120px;
     border-radius: 50%;     /* a circle */
     object-fit: cover;      /* crop the photo to fill the circle */
   }

.. codeplayground:: Try it: a card
   :open: css
   :height: 520

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <div class="card">
     <img src="images/photo.svg" alt="A beach at sunset">
     <h2>My best photo</h2>
     <p>I took this at Bells Beach in the summer holidays.</p>
   </div>

   <img class="avatar" src="images/profile.svg" alt="Sam smiling">

   --- css ---
   body {
     font-family: Arial, sans-serif;
     background-color: #f4f4f4;
   }

   .card {
     width: 280px;
     padding: 20px;
     margin: 15px;
     background-color: white;
     border: 1px solid #ddd;
     border-radius: 12px;
     box-shadow: 0 4px 10px rgb(0 0 0 / 15%);
   }

   .card img {
     width: 100%;
     border-radius: 8px;
   }

   .avatar {
     width: 120px;
     height: 120px;
     border-radius: 50%;     /* a circle */
     object-fit: cover;      /* crop the photo to fill the circle */
   }

----

Display and position
--------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Value
     - Effect
   * - ``display: block;``
     - Starts on a new line and fills the width (like ``<p>``, ``<div>``)
   * - ``display: inline;``
     - Sits in the line of text; width and height are ignored (like ``<a>``)
   * - ``display: inline-block;``
     - Sits in the line but accepts width, height and padding
   * - ``display: none;``
     - Hidden and takes up no space
   * - ``display: flex;``
     - Lays out the children in a row or column
   * - ``display: grid;``
     - Lays out the children in rows **and** columns
   * - ``position: relative;``
     - Nudges the element from where it would be; also makes it the anchor
       for ``absolute`` children
   * - ``position: absolute;``
     - Placed exactly with ``top``, ``right``, ``bottom``, ``left`` inside the
       nearest ``relative`` parent
   * - ``position: fixed;``
     - Stays in the same place on screen while you scroll
   * - ``position: sticky; top: 0;``
     - Scrolls normally, then sticks to the top
   * - ``z-index: 10;``
     - Which element is on top when they overlap (bigger = on top)
   * - ``overflow: hidden;`` / ``auto``
     - What happens to content that does not fit: cut off / add a scroll bar

Example: a sticky header and a badge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   header {
     position: sticky;
     top: 0;
     z-index: 100;
     background-color: #1b5e20;
   }

   .card {
     position: relative;      /* the badge is placed inside this card */
   }

   .badge {
     position: absolute;
     top: 10px;
     right: 10px;
     padding: 4px 10px;
     background-color: #f9c80e;
     border-radius: 20px;
     font-size: 0.8rem;
   }

.. codeplayground:: Try it: a sticky header and a badge
   :open: css
   :height: 300

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <header>My portfolio</header>

   <div class="card">
     <span class="badge">New</span>
     <h2>Bouncing ball GIF</h2>
     <p>My first animation in Photoshop.</p>
   </div>

   <p>Scroll down inside this preview. The header stays at the top.</p>
   <p>Line 1</p><p>Line 2</p><p>Line 3</p><p>Line 4</p><p>Line 5</p>
   <p>Line 6</p><p>Line 7</p><p>Line 8</p><p>Line 9</p><p>Line 10</p>

   --- css ---
   body {
     margin: 0;
     font-family: Arial, sans-serif;
   }

   header {
     position: sticky;
     top: 0;
     z-index: 100;
     padding: 15px;
     color: white;
     background-color: #1b5e20;
   }

   .card {
     position: relative;      /* the badge is placed inside this card */
     margin: 15px;
     padding: 15px;
     border: 1px solid #ddd;
   }

   .badge {
     position: absolute;
     top: 10px;
     right: 10px;
     padding: 4px 10px;
     background-color: #f9c80e;
     border-radius: 20px;
     font-size: 0.8rem;
   }

----

Flexbox
-------

Put ``display: flex;`` on the **parent**. Its **children** line up in a row (or
column).

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - On the parent
     - Values
   * - ``flex-direction``
     - ``row`` (default), ``column``, ``row-reverse``
   * - ``justify-content``
     - Along the row: ``flex-start``, ``center``, ``flex-end``,
       ``space-between``, ``space-around``, ``space-evenly``
   * - ``align-items``
     - Across the row: ``stretch``, ``flex-start``, ``center``, ``flex-end``
   * - ``flex-wrap``
     - ``wrap``: move to the next line when full
   * - ``gap``
     - Space between items: ``20px``

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - On a child
     - Values
   * - ``flex: 1;``
     - Grow to share the spare space equally
   * - ``flex: 0 0 200px;``
     - Stay exactly 200 px (do not grow or shrink)
   * - ``align-self``
     - Line up this one item differently: ``center``, ``flex-end``
   * - ``order``
     - Change the order: ``-1`` moves it first

Example: header with logo left, menu right
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   header {
     display: flex;
     justify-content: space-between;
     align-items: center;
     padding: 10px 30px;
   }

   nav ul {
     display: flex;
     gap: 25px;
     list-style: none;   /* removes the bullets */
   }

.. codeplayground:: Try it: logo left, menu right
   :open: css
   :height: 200

   --- task ---
   Change space-between to center, then to flex-end. What moves?

   --- html ---
   <header>
     <img src="images/logo.svg" alt="Sam's design logo" width="60">
     <nav>
       <ul>
         <li><a href="#">Home</a></li>
         <li><a href="#">Animation</a></li>
         <li><a href="#">Design</a></li>
       </ul>
     </nav>
   </header>

   --- css ---
   body {
     margin: 0;
     font-family: Arial, sans-serif;
   }

   header {
     display: flex;
     justify-content: space-between;
     align-items: center;
     padding: 10px 30px;
     background-color: #1d3557;
   }

   nav ul {
     display: flex;
     gap: 25px;
     list-style: none;   /* removes the bullets */
   }

   nav a {
     color: white;
   }

Example: centre anything
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .centre-box {
     display: flex;
     justify-content: center;   /* across */
     align-items: center;       /* down */
     height: 100vh;
   }

.. codeplayground:: Try it: centre anything
   :open: css
   :height: 240

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <div class="centre-box">
     <p>I am in the middle.</p>
   </div>

   --- css ---
   body {
     margin: 0;
     font-family: Arial, sans-serif;
   }

   .centre-box {
     display: flex;
     justify-content: center;   /* across */
     align-items: center;       /* down */
     height: 100vh;
     background-color: #e8f5e9;
   }

----

Grid
----

Grid lays things out in rows **and** columns, like a table you control with
CSS.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Property
     - Effect
   * - ``display: grid;``
     - Turns on grid for the children
   * - ``grid-template-columns: 1fr 1fr 1fr;``
     - Three equal columns
   * - ``grid-template-columns: repeat(3, 1fr);``
     - The same, written shorter
   * - ``grid-template-columns: 250px 1fr;``
     - A fixed sidebar and a stretchy main column
   * - ``grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));``
     - As many columns as fit, each at least 220 px. **Responsive with no media
       query!**
   * - ``gap: 20px;``
     - Space between rows and columns
   * - ``grid-column: span 2;`` (on a child)
     - The item takes up two columns

Example: a photo gallery
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .gallery {
     display: grid;
     grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
     gap: 15px;
   }

   .gallery img {
     width: 100%;
     height: 200px;
     object-fit: cover;
     border-radius: 8px;
   }

   .gallery .wide {
     grid-column: span 2;    /* a feature photo twice as wide */
   }

.. codeplayground:: Try it: a photo gallery
   :open: css
   :height: 520

   --- task ---
   Change 220px to 150px. More columns fit. Then remove the wide class from the first picture.

   --- html ---
   <div class="gallery">
     <img class="wide" src="images/photo.svg" alt="A beach at sunset">
     <img src="images/work1.svg" alt="Bouncing ball GIF">
     <img src="images/work2.svg" alt="Riverbend garden post">
     <img src="images/work3.svg" alt="Skate park banner">
     <img src="images/pizza.svg" alt="A pizza with lots of toppings">
     <img src="images/dog.svg" alt="Cartoon of a brown dog">
   </div>

   --- css ---
   body {
     font-family: Arial, sans-serif;
   }

   .gallery {
     display: grid;
     grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
     gap: 15px;
   }

   .gallery img {
     width: 100%;
     height: 200px;
     object-fit: cover;
     border-radius: 8px;
   }

   .gallery .wide {
     grid-column: span 2;    /* a feature photo twice as wide */
   }

----

Responsive design
-----------------

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Code
     - Effect
   * - ``@media (max-width: 600px) { ... }``
     - Rules inside only apply on screens **600 px or narrower** (phones)
   * - ``@media (min-width: 900px) { ... }``
     - Rules inside only apply on screens **900 px or wider**
   * - ``img { max-width: 100%; height: auto; }``
     - Images shrink to fit their box
   * - ``max-width: 1000px; margin: 0 auto;``
     - A centred page wrapper that never gets too wide

Example: three columns on a laptop, one on a phone
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .cards {
     display: grid;
     grid-template-columns: repeat(3, 1fr);
     gap: 20px;
   }

   @media (max-width: 900px) {
     .cards {
       grid-template-columns: repeat(2, 1fr);
     }
   }

   @media (max-width: 600px) {
     .cards {
       grid-template-columns: 1fr;
     }

     nav ul {
       flex-direction: column;
       text-align: center;
     }
   }

.. codeplayground:: Try it: three columns, then one
   :open: css
   :height: 360

   --- task ---
   The media queries use the width of the preview. Make your browser window narrower, or change 600px to 1200px, and watch the columns change.

   --- html ---
   <div class="cards">
     <div class="card">One</div>
     <div class="card">Two</div>
     <div class="card">Three</div>
     <div class="card">Four</div>
     <div class="card">Five</div>
     <div class="card">Six</div>
   </div>

   --- css ---
   body {
     font-family: Arial, sans-serif;
   }

   .card {
     padding: 30px;
     text-align: center;
     background-color: #e3f2fd;
     border-radius: 8px;
   }

   .cards {
     display: grid;
     grid-template-columns: repeat(3, 1fr);
     gap: 20px;
   }

   @media (max-width: 900px) {
     .cards {
       grid-template-columns: repeat(2, 1fr);
     }
   }

   @media (max-width: 600px) {
     .cards {
       grid-template-columns: 1fr;
     }
   }

----

Transitions, transforms and animation
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Code
     - Effect
   * - ``transition: all 0.3s ease;``
     - Changes happen smoothly over 0.3 seconds instead of instantly
   * - ``transform: scale(1.1);``
     - Makes it 10% bigger
   * - ``transform: rotate(10deg);``
     - Turns it 10 degrees clockwise
   * - ``transform: translateY(-5px);``
     - Moves it up 5 px (``translateX`` moves across)
   * - ``cursor: pointer;``
     - Shows the hand cursor, so users know they can click
   * - ``@keyframes name { from { } to { } }``
     - Defines the frames of an animation
   * - ``animation: name 2s infinite;``
     - Plays the animation (name, length, how many times)

Example: a card that lifts on hover
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .card {
     transition: transform 0.3s ease, box-shadow 0.3s ease;
   }

   .card:hover {
     transform: translateY(-8px);
     box-shadow: 0 12px 20px rgb(0 0 0 / 25%);
   }

.. codeplayground:: Try it: a card that lifts on hover
   :open: css
   :height: 260

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <div class="card">
     <h2>Hover over me</h2>
     <p>I lift up and my shadow grows.</p>
   </div>

   --- css ---
   body {
     font-family: Arial, sans-serif;
     padding: 30px;
   }

   .card {
     width: 240px;
     padding: 20px;
     background-color: white;
     border-radius: 12px;
     box-shadow: 0 4px 10px rgb(0 0 0 / 15%);
     transition: transform 0.3s ease, box-shadow 0.3s ease;
   }

   .card:hover {
     transform: translateY(-8px);
     box-shadow: 0 12px 20px rgb(0 0 0 / 25%);
   }

Example: a button
~~~~~~~~~~~~~~~~~

.. code-block:: css

   .button {
     display: inline-block;
     padding: 12px 28px;
     background-color: #2e7d32;
     color: white;
     font-weight: bold;
     text-decoration: none;
     border: none;
     border-radius: 30px;
     cursor: pointer;
     transition: background-color 0.2s;
   }

   .button:hover,
   .button:focus {
     background-color: #1b5e20;
   }

.. codeplayground:: Try it: a button
   :open: css
   :height: 180

   --- task ---
   Change one number or colour at a time and watch the preview change.

   --- html ---
   <a class="button" href="#">Book now</a>

   --- css ---
   body {
     font-family: Arial, sans-serif;
     padding: 30px;
   }

   .button {
     display: inline-block;
     padding: 12px 28px;
     background-color: #2e7d32;
     color: white;
     font-weight: bold;
     text-decoration: none;
     border: none;
     border-radius: 30px;
     cursor: pointer;
     transition: background-color 0.2s;
   }

   .button:hover,
   .button:focus {
     background-color: #1b5e20;
   }

Example: a bouncing ball (keyframes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Keyframes in CSS work like the key frames in your Photoshop animations. You set
the start and the end, and the browser makes the frames in between.

.. code-block:: css

   .ball {
     width: 60px;
     height: 60px;
     background-color: tomato;
     border-radius: 50%;
     animation: bounce 1s ease-in-out infinite alternate;
   }

   @keyframes bounce {
     from { transform: translateY(0); }
     to   { transform: translateY(-150px); }
   }

   /* Respect users who have turned off animation in their settings */
   @media (prefers-reduced-motion: reduce) {
     .ball { animation: none; }
   }

.. codeplayground:: Try it: a bouncing ball
   :open: css
   :height: 280

   --- task ---
   Change 1s to 0.4s, then change ease-in-out to linear. Which looks more like a real bounce? (If the ball does not move, your computer is set to reduce motion.)

   --- html ---
   <div class="ball"></div>

   --- css ---
   body {
     padding-top: 170px;
     padding-left: 40px;
   }

   .ball {
     width: 60px;
     height: 60px;
     background-color: tomato;
     border-radius: 50%;
     animation: bounce 1s ease-in-out infinite alternate;
   }

   @keyframes bounce {
     from { transform: translateY(0); }
     to   { transform: translateY(-150px); }
   }

   /* Respect users who have turned off animation in their settings */
   @media (prefers-reduced-motion: reduce) {
     .ball { animation: none; }
   }

----

Styling lists, tables and forms
-------------------------------

.. code-block:: css

   /* Lists */
   ul.ticks {
     list-style: none;           /* remove bullets */
     padding-left: 0;
   }

   ul.ticks li::before {
     content: "✔ ";
     color: #2e7d32;
   }

   /* Tables */
   table {
     border-collapse: collapse;  /* single lines between cells */
     width: 100%;
   }

   th, td {
     border: 1px solid #ccc;
     padding: 8px 12px;
     text-align: left;
   }

   thead th {
     background-color: #2e7d32;
     color: white;
   }

   /* Forms */
   label {
     display: block;             /* each label on its own line */
     margin-top: 12px;
     font-weight: bold;
   }

   input, select, textarea {
     width: 100%;
     padding: 8px;
     border: 1px solid #999;
     border-radius: 6px;
     font: inherit;              /* use the page font, not the browser's */
   }

----

Check your understanding
------------------------

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      What does ``ul > li`` select?

      [x] ``<li>`` elements directly inside a ``<ul>`` | Yes. ``>`` means direct child.
      [ ] Every ``<li>`` and every ``<ul>`` | That would be ``ul, li``.
      [ ] Lists bigger than their items | ``>`` is not "greater than" in CSS.
      [ ] The ``<li>`` straight after a ``<ul>`` | That would be ``ul + li``.

   .. multichoice::

      What does ``margin: 10px 20px;`` do?

      [x] Top and bottom 10 px, left and right 20 px | Yes.
      [ ] Top 10 px, bottom 20 px | Two values mean top/bottom then left/right.
      [ ] Left 10 px, right 20 px | Two values mean top/bottom then left/right.
      [ ] All sides 30 px | Values are not added together.

   .. multichoice::

      Which rule makes table rows stripy?

      [x] ``tr:nth-child(even) { background-color: #eee; }`` | Yes.
      [ ] ``tr:hover { background-color: #eee; }`` | Only the row under the mouse.
      [ ] ``tr:first-child { background-color: #eee; }`` | Only the first row.
      [ ] ``table { stripes: on; }`` | Not a real property.

   .. multichoice::

      Which property makes a change happen smoothly over time?

      [x] ``transition`` | Yes.
      [ ] ``transform`` | That moves, scales or rotates.
      [ ] ``animation-speed`` | Not a real property.
      [ ] ``smooth`` | Not a real property.

   .. multichoice::

      Which grid rule fits as many 220 px (or wider) columns as there is room for?

      [x] ``repeat(auto-fit, minmax(220px, 1fr))`` | Yes.
      [ ] ``repeat(3, 220px)`` | Always three columns.
      [ ] ``220px auto`` | Two columns only.
      [ ] ``1fr 1fr 1fr`` | Always three columns.

   .. multichoice::

      ``<p id="hi" class="intro">`` has three rules for ``color``: one on ``p``, one on ``.intro`` and one on ``#hi``. Which wins?

      [x] ``#hi`` | Yes. An id is more specific than a class or an element.
      [ ] ``.intro`` | A class loses to an id.
      [ ] ``p`` | An element selector is the weakest.
      [ ] Whichever is written first | Order only matters when specificity is equal.

   .. multichoice::

      How do you make a square image into a circle?

      [x] ``border-radius: 50%;`` | Yes.
      [ ] ``shape: circle;`` | Not a real property.
      [ ] ``border: round;`` | Not a valid value.
      [ ] ``transform: circle;`` | Not a valid value.
