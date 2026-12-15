====================================
Adding interactivity with JavaScript
====================================

.. admonition:: Learning intentions

   * Link a JavaScript file to a page
   * Use variables, functions and events
   * Explain that page elements are **objects** with properties and methods
   * Build a dark mode button and a clickable image gallery
   * Use the browser console to find and fix errors

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`JavaScript`: the language that makes pages interactive
   * :term:`Variable`: a named container that stores a value
   * :term:`Function`: a named block of code you can use again
   * :term:`Event`: an action on a page, such as a click
   * :term:`DOM`: the browser's model of the page, which JavaScript can change
   * :term:`Property`: the thing you are changing, such as color
   * :term:`Method`: an action an object can do
   * :term:`Console`: the developer tools panel that shows JavaScript errors

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Read `The building blocks`_ and `Events`_.
      #. Do `Tutorial 1: dark mode button`_.
      #. Fix all three bugs in `Bug hunt`_.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Do `Tutorial 2: a clickable gallery`_.
      * Try the `Extension challenges`_: a back to top button, a time-of-day greeting, or a show/hide section.

----

What JavaScript does
--------------------

HTML is the structure and CSS is the look. **JavaScript** is the behaviour: it
makes things happen when the user clicks, types or scrolls. It is a real
programming language, like Python.

Linking a script
~~~~~~~~~~~~~~~~

Put your code in a file called ``script.js`` and link it at the **end** of the
``<body>``, so the page loads first:

.. code-block:: html

   <body>
     ... your page ...
     <script src="script.js"></script>
   </body>

----

The building blocks
-------------------

If you have used Python, much of this will look familiar.

.. list-table::
   :header-rows: 1
   :widths: 25 40 35

   * - Idea
     - JavaScript
     - Python
   * - Variable
     - ``let score = 0;``
     - ``score = 0``
   * - Constant
     - ``const name = "Sam";``
     - (by convention) ``NAME = "Sam"``
   * - Print for testing
     - ``console.log(score);``
     - ``print(score)``
   * - If statement
     - ``if (score > 10) { ... }``
     - ``if score > 10:``
   * - Function
     - ``function sayHi() { ... }``
     - ``def say_hi():``
   * - Comment
     - ``// a comment``
     - ``# a comment``

* JavaScript uses ``{ }`` for blocks instead of indentation (but **indent anyway**
  so it is readable).
* Lines end with a semicolon ``;``.
* Names are usually written in **camelCase**: ``darkModeButton``.

----

Elements are objects
--------------------

When the browser reads your HTML it builds a model of the page called the
**DOM** (Document Object Model). Every element becomes an **object**. Objects
have:

* **Properties**: information about the object, such as ``textContent`` (its
  text) or ``src`` (an image's file).
* **Methods**: things the object can do, such as ``addEventListener()`` or
  ``classList.toggle()``.

.. code-block:: javascript

   // Find an element and store the object in a variable
   const heading = document.querySelector("h1");

   // Change a property
   heading.textContent = "Welcome back!";

   // Use a method
   heading.classList.add("highlight");

``document.querySelector()`` finds the **first** element that matches a CSS
selector, so you can use ``"h1"``, ``".card"`` or ``"#menu"``, just like in CSS.

----

Events
------

An **event** is something that happens, like a click. You tell an element to
**listen** for an event and run a function when it happens.

.. code-block:: javascript

   const button = document.querySelector("#hello-button");

   function showMessage() {
     alert("Hello!");
   }

   button.addEventListener("click", showMessage);

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Event
     - Happens when
   * - ``click``
     - The element is clicked or tapped
   * - ``mouseover``
     - The mouse moves onto the element
   * - ``input``
     - The user types in a text box
   * - ``submit``
     - A form is submitted
   * - ``keydown``
     - A key is pressed

----

Tutorial 1: dark mode button
----------------------------

Open the ``08_javascript`` folder from the kit.

Step 1: HTML
~~~~~~~~~~~~

Add a button inside your ``<header>``:

.. code-block:: html

   <button id="theme-button">Dark mode</button>

Step 2: CSS
~~~~~~~~~~~

Add styles for a ``dark`` class on the body:

.. code-block:: css

   body.dark {
     background-color: #121212;
     color: #eeeeee;
   }

   body.dark a {
     color: #8ab4f8;
   }

Step 3: JavaScript
~~~~~~~~~~~~~~~~~~

In ``script.js``:

.. code-block:: javascript

   const themeButton = document.querySelector("#theme-button");

   function toggleTheme() {
     document.body.classList.toggle("dark");

     // Change the button text to match
     if (document.body.classList.contains("dark")) {
       themeButton.textContent = "Light mode";
     } else {
       themeButton.textContent = "Dark mode";
     }
   }

   themeButton.addEventListener("click", toggleTheme);

``classList.toggle("dark")`` adds the class if it is missing and removes it if it
is there. The **CSS** does the styling; the **JavaScript** only switches the class.
This keeps the three languages doing their own jobs.

Try it in the playground
~~~~~~~~~~~~~~~~~~~~~~~~

The HTML and CSS are ready. Write the JavaScript in the **JavaScript** tab,
press **Run**, then click the button in the preview. Open the **Console** to see
your ``console.log`` messages and any errors.

.. codeplayground:: Dark mode button
   :open: js
   :editor-height: 260
   :height: 220

   --- task ---
   Make the button switch dark mode on and off. Use ``querySelector`` to find
   the button, write a function that toggles the ``dark`` class on
   ``document.body``, and connect it with ``addEventListener``. Add
   ``console.log("Theme changed");`` inside your function, run it and click the
   button.

   --- html ---
   <header>
     <h1>My portfolio</h1>
     <button id="theme-button">Dark mode</button>
   </header>
   <p>Welcome to my site. I make GIFs, posters and websites.</p>
   <p>Read about <a href="#">my work</a>.</p>

   --- css ---
   body { font-family: Arial, sans-serif; padding: 10px 20px; transition: background 0.3s; }
   body.dark { background-color: #121212; color: #eeeeee; }
   body.dark a { color: #8ab4f8; }
   button { padding: 8px 14px; border-radius: 6px; cursor: pointer; }

   --- js ---
   // 1. Find the button and store it in a constant


   // 2. Write a function called toggleTheme


   // 3. Run toggleTheme when the button is clicked

   --- checks ---
   js: querySelector\(\s*["']#theme-button["']\s*\) | You found the button with querySelector("#theme-button")
   js: function\s+toggleTheme|toggleTheme\s*=\s*(\(|function) | You wrote a function called toggleTheme
   js: classList\.toggle\(\s*["']dark["']\s*\) | The function toggles the dark class
   js: addEventListener\(\s*["']click["'] | The button listens for a click
   console: Theme changed | You clicked the button and saw "Theme changed" in the console
   noerrors: yes | No errors in the console

   --- solution-js ---
   const themeButton = document.querySelector("#theme-button");

   function toggleTheme() {
     document.body.classList.toggle("dark");
     console.log("Theme changed");

     if (document.body.classList.contains("dark")) {
       themeButton.textContent = "Light mode";
     } else {
       themeButton.textContent = "Dark mode";
     }
   }

   themeButton.addEventListener("click", toggleTheme);

----

Tutorial 2: a clickable gallery
-------------------------------

Show one big image. When a small thumbnail is clicked, the big image changes.

.. code-block:: html

   <img id="big-image" src="images/work1.png" alt="Bouncing ball GIF">

   <div class="thumbnails">
     <img src="images/work1.png" alt="Bouncing ball GIF">
     <img src="images/work2.png" alt="Riverbend garden post">
     <img src="images/work3.png" alt="Skate park banner">
   </div>

.. code-block:: css

   .thumbnails {
     display: flex;
     gap: 10px;
   }

   .thumbnails img {
     width: 100px;
     cursor: pointer;
     border: 3px solid transparent;
   }

   .thumbnails img.selected {
     border-color: #f9c80e;
   }

.. code-block:: javascript

   const bigImage = document.querySelector("#big-image");
   const thumbnails = document.querySelectorAll(".thumbnails img");

   function showImage(event) {
     const clicked = event.target;          // the thumbnail that was clicked
     bigImage.src = clicked.src;            // copy its picture
     bigImage.alt = clicked.alt;            // and its alt text

     // Move the yellow border to the clicked thumbnail
     for (const thumb of thumbnails) {
       thumb.classList.remove("selected");
     }
     clicked.classList.add("selected");
   }

   for (const thumb of thumbnails) {
     thumb.addEventListener("click", showImage);
   }

``querySelectorAll`` finds **all** matching elements, and the ``for`` loop adds the
same event listener to each one. Notice that ``showImage`` is one **reusable
function** used by every thumbnail: this is **modular** code.

Try it in the playground
~~~~~~~~~~~~~~~~~~~~~~~~

The gallery below has the HTML and CSS done, and pictures ready to use. Finish
the JavaScript so that clicking a thumbnail shows it in the big image.

.. codeplayground:: Clickable gallery
   :open: js
   :editor-height: 300
   :height: 380

   --- html ---
   <img id="big-image" src="images/work1.svg" alt="Bouncing ball GIF">

   <div class="thumbnails">
     <img src="images/work1.svg" alt="Bouncing ball GIF" class="selected">
     <img src="images/work2.svg" alt="Riverbend garden post">
     <img src="images/work3.svg" alt="Skate park banner">
   </div>

   --- css ---
   body { font-family: Arial, sans-serif; }
   #big-image { width: 100%; max-width: 420px; display: block; margin-bottom: 10px; border-radius: 8px; }
   .thumbnails { display: flex; gap: 10px; }
   .thumbnails img { width: 100px; cursor: pointer; border: 3px solid transparent; border-radius: 6px; }
   .thumbnails img.selected { border-color: #f9c80e; }

   --- js ---
   const bigImage = document.querySelector("#big-image");
   const thumbnails = document.querySelectorAll(".thumbnails img");

   function showImage(event) {
     const clicked = event.target;
     // Copy the clicked picture's src and alt into bigImage


     // Move the yellow border: remove "selected" from every thumb,
     // then add it to the clicked one

   }

   for (const thumb of thumbnails) {
     thumb.addEventListener("click", showImage);
   }

   --- checks ---
   js: bigImage\.src\s*=\s*clicked\.src | The big image gets the clicked picture's src
   js: bigImage\.alt\s*=\s*clicked\.alt | The big image gets the clicked picture's alt text
   js: classList\.remove\(\s*["']selected["'] | The old border is removed
   js: clicked\.classList\.add\(\s*["']selected["'] | The clicked thumbnail gets the border
   noerrors: yes | No errors in the console

   --- solution-js ---
   const bigImage = document.querySelector("#big-image");
   const thumbnails = document.querySelectorAll(".thumbnails img");

   function showImage(event) {
     const clicked = event.target;
     bigImage.src = clicked.src;
     bigImage.alt = clicked.alt;

     for (const thumb of thumbnails) {
       thumb.classList.remove("selected");
     }
     clicked.classList.add("selected");
   }

   for (const thumb of thumbnails) {
     thumb.addEventListener("click", showImage);
   }

----

Debugging JavaScript
--------------------

When JavaScript breaks, nothing happens, so you need the **console**.

#. Press **F12** and click the **Console** tab.
#. Red messages are errors. Each shows the file and **line number**.
#. Add ``console.log("got here");`` inside a function to check it runs.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Error message
     - Likely cause
   * - ``Cannot read properties of null``
     - ``querySelector`` found nothing. Check the id or class spelling, and that
       ``#`` or ``.`` is included.
   * - ``... is not defined``
     - A typo in a variable or function name. JavaScript is **case sensitive**:
       ``themebutton`` is not ``themeButton``.
   * - ``Unexpected token``
     - A missing or extra bracket, brace or quote.
   * - No error, nothing happens
     - Is the ``<script>`` tag linked? Did you save? Is the event name spelled
       ``"click"``?

Bug hunt
~~~~~~~~

This code should show a greeting when the button is clicked, but it has
**three bugs**. Press **Run** and read the red errors in the **Console**: each
one tells you the line number. Fix one bug, run again, and repeat.

.. codeplayground:: Fix the greeting
   :open: js
   :editor-height: 220
   :height: 160

   --- html ---
   <button id="greet-button">Say hello</button>
   <p id="message"></p>

   --- js ---
   const button = document.querySelector("#greet-buton");
   const message = document.querySelector("#message");

   function sayHello() {
     message.textContent = "Hello, welcome to my site!";
     console.log("Greeting shown")
   }

   button.addEventListner("click", sayhello);

   --- checks ---
   js: querySelector\(\s*["']#greet-button["'] | Bug 1: the id is spelled correctly
   js: addEventListener\( | Bug 2: addEventListener is spelled correctly
   js: addEventListener\(\s*["']click["']\s*,\s*sayHello\s*\) | Bug 3: the function name matches exactly (capital H)
   console: Greeting shown | The button works: you clicked it and the console says "Greeting shown"
   noerrors: yes | No errors in the console

   --- solution-js ---
   const button = document.querySelector("#greet-button");
   const message = document.querySelector("#message");

   function sayHello() {
     message.textContent = "Hello, welcome to my site!";
     console.log("Greeting shown");
   }

   button.addEventListener("click", sayHello);

----

Extension challenges
--------------------

* Make a **"back to top"** button that runs ``window.scrollTo(0, 0);``.
* Add a **greeting** that says "Good morning", "Good afternoon" or "Good evening"
  using ``new Date().getHours()`` and an ``if``/``else if``/``else``.
* Make a **show/hide** section: a button that toggles a ``hidden`` class on a
  paragraph.

----

Check your understanding
------------------------

.. ordering:: javascript

   const button = document.querySelector("#theme-button");
   function toggleTheme() {
     document.body.classList.toggle("dark");
   }
   button.addEventListener("click", toggleTheme);

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      Where is the best place to put ``<script src="script.js"></script>``?

      [x] At the end of the ``<body>`` | Yes. The page elements exist before the script runs.
      [ ] Before ``<!DOCTYPE html>`` | Nothing goes before the doctype.
      [ ] Inside the ``<title>`` | No.
      [ ] In the CSS file | No.

   .. multichoice::

      What does ``document.querySelector("#menu")`` do?

      [x] Finds the element with the id ``menu`` | Yes.
      [ ] Creates a new menu | No.
      [ ] Deletes the menu | No.
      [ ] Finds all elements with the class ``menu`` | Class uses a dot, and this finds only the first.

   .. multichoice::

      In ``heading.textContent = "Hi";``, what is ``textContent``?

      [x] A property of the heading object | Yes.
      [ ] A method | Methods are called with brackets, like ``toggle()``.
      [ ] An event | No.
      [ ] A CSS selector | No.

   .. multichoice::

      What does ``classList.toggle("dark")`` do?

      [x] Adds the class if it is missing, removes it if it is there | Yes.
      [ ] Always adds the class | That is ``add``.
      [ ] Always removes the class | That is ``remove``.
      [ ] Changes the colour to black | The CSS does the styling.

   .. multichoice::

      The console says ``Cannot read properties of null``. What is the most likely cause?

      [x] ``querySelector`` did not find the element, often because of a spelling mistake | Yes.
      [ ] The CSS file is missing | That would not cause this error.
      [ ] The image is too big | No.
      [ ] JavaScript is turned off | Then there would be no error.

   .. multichoice::

      Which event runs when a button is clicked or tapped?

      [x] ``click`` | Yes.
      [ ] ``press`` | Not a standard event name.
      [ ] ``tap`` | Not a standard event name.
      [ ] ``submit`` | That is for forms.

.. clozegroup::
   :show-instant-feedback:

   .. cloze:: text

      The model of the page that JavaScript can change is called the @@DOM@@.
      Information about an object such as its text is a @@property@@.
      Something an object can do such as toggle a class is a @@method@@.
      Something that happens such as a click is an @@event@@.
      To print a message for testing you use console.@@log@@.
