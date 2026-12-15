=================
CSS basics
=================

.. admonition:: Learning intentions

   * Link a CSS file to an HTML page
   * Write CSS rules with selectors, properties and values
   * Style text, colours and backgrounds
   * Use classes and ids to style particular elements

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`CSS`: the language for how a page looks
   * :term:`External CSS`: CSS in a separate .css file linked to every page
   * :term:`Selector`: the part of a CSS rule that chooses what to style
   * :term:`Property`: the thing you are changing, such as color
   * :term:`Class`: a name for a group of elements, styled with .name
   * :term:`ID`: a unique name for one element, styled with #name
   * :term:`Debugging`: finding and fixing mistakes in code

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Read `What CSS looks like`_, `Linking a stylesheet`_ and `Three places to put CSS`_.
      #. Read `Classes and ids`_.
      #. Do `Tutorial: style your fact page`_.
      #. Get every tick in `Practise in the playground`_.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Add a font from **Google Fonts** (see the Google Fonts section below).
      * Use `Hover and focus states`_ and `Colour variables`_ to make a button in your brand colours.
      * Explain `The cascade`_ to a classmate, using Inspect to show a rule that lost.

----

What CSS looks like
-------------------

CSS (Cascading Style Sheets) is a list of **rules**. Each rule says **what** to
style and **how**.

.. figure:: images/css_rule.svg
   :width: 100%
   :alt: Diagram of a CSS rule: selector h1, then curly braces containing the declaration color colon navy semicolon, labelled property and value

   The parts of a CSS rule.

.. code-block:: css

   h1 {
     color: navy;
     font-size: 48px;
   }

* ``h1`` is the **selector**: which elements to style.
* ``color: navy;`` is a **declaration**.
* ``color`` is the **property**, ``navy`` is the **value**.
* Each declaration ends with a **semicolon** ``;``.
* The declarations go inside **curly braces** ``{ }``.

.. important::

   CSS uses **American spelling**: ``color``, ``center``, ``gray``. If you write
   ``colour`` or ``centre`` in your CSS, it will not work. (Keep using Australian
   spelling in your page **content**.)

----

Linking a stylesheet
--------------------

Put your CSS in its own file, such as ``style.css``. Then link it inside the
``<head>`` of **every** page:

.. code-block:: html

   <head>
     <meta charset="UTF-8">
     <title>My page</title>
     <link rel="stylesheet" href="style.css">
   </head>

Now one CSS file can style your whole website.

Three places to put CSS
~~~~~~~~~~~~~~~~~~~~~~~

A linked file is the best place for CSS, but it is not the only place. There are
**three** ways to add CSS to a page, and you need to know all three.

.. list-table::
   :header-rows: 1
   :widths: 16 44 40

   * - Method
     - Where the CSS goes
     - Example
   * - **Inline**
     - Inside one element, in a ``style`` attribute
     - ``<p style="color: red;">Sale today</p>``
   * - **Internal**
     - Inside a ``<style>`` element in the ``<head>`` of one page
     - ``<style> p { color: red; } </style>``
   * - **External**
     - In a separate ``.css`` file, linked from the ``<head>`` of every page
     - ``<link rel="stylesheet" href="style.css">``

Here is the same red paragraph done all three ways:

.. code-block:: html

   <!-- Inline: styles this one paragraph only -->
   <p style="color: red;">Sale today</p>

   <!-- Internal: styles every paragraph on this page -->
   <head>
     <style>
       p { color: red; }
     </style>
   </head>

   <!-- External: styles every paragraph on every page that links style.css -->
   <head>
     <link rel="stylesheet" href="style.css">
   </head>

Advantages and disadvantages
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 16 42 42

   * - Method
     - Advantage
     - Disadvantage
   * - **Inline**
     - Quick for testing one change on one element. It beats other rules, so
       it is easy to see the result.
     - You must repeat it on every element, so a site-wide change means editing
       hundreds of tags. It mixes content and presentation.
   * - **Internal**
     - Everything for a one-page site is in one file, which is handy for a
       single page or a quick demo.
     - The styles only work on that page. A second page needs its own copy, and
       the copies soon stop matching.
   * - **External**
     - One file styles **every** page. Change one line and the whole site
       updates. Pages stay consistent, the HTML stays tidy, and the browser saves
       (caches) the file, so later pages load faster.
     - Pages look plain if the CSS file is missing, renamed or the link path is
       wrong. The browser needs one extra file to download the first time.

.. tip::

   **Which should I use?** Use an **external** stylesheet for any site with more
   than one page. It is the professional choice, and the website assessment
   requires it. Use internal CSS only for a one-page demo, and inline CSS only to
   test something quickly.

.. classifying::
   :delimiter: =>
   :bins: Inline, Internal, External
   :instructions: Which method is being described?

   A style attribute inside one tag => Inline
   Styles one element and nothing else => Inline
   A <style> element in the head of the page => Internal
   Styles one page, but not the other pages of the site => Internal
   A separate .css file joined with a <link> tag => External
   Change one line and every page of the site updates => External

.. structuredquestion:: Choosing a CSS method
   :total-marks: 4

   .. subquestion:: State one advantage and one disadvantage of using external CSS.
      :marks: 2

      .. model-answer::

         Advantage: one stylesheet controls every page, so a change (such as a new
         heading colour) only has to be made once. Disadvantage: if the CSS file is
         missing or the link path is wrong, the pages show with no styling.

      .. marking-guidance::

         1 mark for a correct advantage; 1 mark for a correct disadvantage. Each
         must say *why*, not just name a feature.

   .. subquestion:: A netball club wants a 12-page website where every page has the same colours and fonts. Justify whether internal or external CSS should be used.
      :marks: 2

      .. model-answer::

         External CSS should be used. All 12 pages can link to one stylesheet, so
         every page looks the same, and a change such as a new club colour is made
         once instead of 12 times. With internal CSS each page would need its own
         copy, which is slow to update and easy to get out of step.

      .. marking-guidance::

         1 mark for choosing external CSS with a reason; 1 mark for explaining why
         internal CSS would be worse for 12 pages.


----

Useful properties
-----------------

Text
~~~~

.. code-block:: css

   body {
     font-family: "Segoe UI", Arial, sans-serif;  /* first choice, backups, then generic */
     font-size: 18px;
     line-height: 1.6;           /* leading: space between lines */
     color: #222222;
   }

   h1 {
     font-size: 2.5rem;          /* 2.5 times the base size */
     font-weight: bold;
     text-align: center;
     letter-spacing: 2px;        /* tracking */
     text-transform: uppercase;
   }

   a {
     color: #2e7d32;
     text-decoration: none;      /* removes the underline */
   }

   a:hover {
     text-decoration: underline; /* underline when the mouse is over it */
   }

Colours and backgrounds
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   body {
     background-color: #fff8e7;
   }

   header {
     background-color: rgb(46, 125, 50);
     color: white;
   }

   .hero {
     background-image: url("images/beach.jpg");
     background-size: cover;    /* fill the box, cropping if needed */
   }

Colours can be written as **names** (``tomato``), **hex** (``#ff6347``) or
**rgb** (``rgb(255, 99, 71)``). These are the same RGB colours you used in
:doc:`/graphic_design/gd_02_colour`.

Units
~~~~~

.. list-table::
   :header-rows: 1
   :widths: 15 85

   * - Unit
     - Meaning
   * - ``px``
     - Pixels. A fixed size.
   * - ``%``
     - A percentage of the box it is inside.
   * - ``rem``
     - A multiple of the page's base font size (usually 16 px). ``2rem`` = 32 px.
       Good for text because it respects the user's settings.
   * - ``vw`` / ``vh``
     - A percentage of the browser window's width or height.

Google Fonts
~~~~~~~~~~~~

#. Go to `Google Fonts <https://fonts.google.com>`_ and choose a font.
#. Click **Get font**, then **Get embed code**.
#. Copy the ``<link>`` lines into your ``<head>`` **above** your own stylesheet.
#. Use the font in CSS, for example ``font-family: "Nunito", sans-serif;``.

----

Classes and ids
---------------

Sometimes you only want to style **some** paragraphs, not all of them.

.. code-block:: html

   <p class="highlight">This paragraph is special.</p>
   <p>This one is normal.</p>
   <div id="footer-note">Made by Sam</div>

.. code-block:: css

   .highlight {            /* a dot means a class */
     background-color: #f9c80e;
     padding: 10px;
   }

   #footer-note {          /* a hash means an id */
     font-size: 14px;
   }

.. list-table::
   :header-rows: 1
   :widths: 15 15 70

   * - Selector
     - Written as
     - Use
   * - Element
     - ``p``
     - Every element of that type
   * - Class
     - ``.highlight``
     - Any elements with that class. Can be used **many** times on a page.
   * - Id
     - ``#footer-note``
     - **One** element only. Each id must be unique on the page.

Grouping and descendant selectors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   h1, h2, h3 {         /* a comma: style all three */
     font-family: "Nunito", sans-serif;
   }

   nav a {              /* a space: links INSIDE nav only */
     color: white;
   }

The cascade
~~~~~~~~~~~

What happens if two rules disagree? CSS follows the **cascade**:

#. A **more specific** selector wins: an id beats a class, and a class beats an
   element.
#. If they are equally specific, the rule written **later** wins.

----

More CSS examples
-----------------

Hover and focus states
~~~~~~~~~~~~~~~~~~~~~~

**Pseudo-classes** style an element when something happens to it. They start
with a colon.

.. code-block:: css

   a:hover        { color: tomato; }         /* mouse over */
   a:focus        { outline: 3px solid gold; } /* reached with the Tab key */
   a:visited      { color: purple; }          /* already clicked */
   li:first-child { font-weight: bold; }      /* first item in a list */
   tr:nth-child(even) { background-color: #f2f2f2; }  /* stripy rows */

Borders, corners and shadows
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: css

   .fact-box {
     background-color: #e8f5e9;
     border-left: 6px solid #2e7d32;   /* a coloured bar on the left */
     border-radius: 8px;               /* rounded corners */
     padding: 15px;
     box-shadow: 0 2px 6px rgb(0 0 0 / 20%);  /* across, down, blur, colour */
   }

A button made from a link
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: html

   <a href="facts.html" class="button">Read the facts</a>

.. code-block:: css

   .button {
     display: inline-block;
     padding: 10px 24px;
     background-color: #2e7d32;
     color: white;
     text-decoration: none;
     border-radius: 25px;
     transition: background-color 0.2s;   /* change colour smoothly */
   }

   .button:hover {
     background-color: #1b5e20;
   }

Colour variables
~~~~~~~~~~~~~~~~

Store your colour scheme once and reuse it:

.. code-block:: css

   :root {
     --brand: #2e7d32;
     --accent: #f9c80e;
   }

   h1     { color: var(--brand); }
   .button { background-color: var(--accent); }

----

Tutorial: style your fact page
------------------------------

#. Open the ``04_css_basics`` folder (or your own fact page).
#. Create a new file called ``style.css`` next to ``index.html``.
#. Link it in the ``<head>`` of every page.
#. Add rules to:

   * set a font, base size and line height on ``body``
   * set a background colour on ``body``
   * style ``h1`` and ``h2`` with a heading font and a brand colour
   * remove link underlines and add a ``:hover`` style
   * make a class ``.fact-box`` with a background colour and some padding, and
     use it on one paragraph

#. Use **3 colours or fewer**, chosen with a colour scheme (hex codes).
#. Check: is the text easy to read? Is there enough contrast?

Practise in the playground
~~~~~~~~~~~~~~~~~~~~~~~~~~

The HTML is done for you. Click the **CSS** tab and style the page. Use the
syntax: ``selector { property: value; }``.

.. codeplayground:: Style the fact page
   :open: css
   :editor-height: 260
   :height: 340

   --- task ---
   In the **CSS** tab: give the ``body`` a font and a background colour, give
   the ``h1`` a brand colour, style the ``.fact-box`` class with a background and
   padding, and add a ``:hover`` colour for links. Then use the ``fact-box``
   class on a second paragraph in the **HTML** tab.

   --- html ---
   <h1>Koalas</h1>
   <p>Koalas live in eucalyptus forests in eastern Australia.</p>
   <p class="fact-box">A koala sleeps for up to 20 hours a day.</p>
   <p>They eat about 500 g of leaves every day.</p>
   <p>Read more at the <a href="https://www.savethekoala.com">Australian Koala Foundation</a>.</p>

   --- css ---
   /* Style the body */
   body {

   }

   /* Add your rules below */

   --- checks ---
   css: body\s*\{[^}]*font-family\s*: | The body has a font-family
   css: body\s*\{[^}]*background(-color)?\s*: | The body has a background colour
   css: (^|[\s,}])h1\s*\{([^}]*[\s;])?color\s*: | The h1 has a colour
   css: \.fact-box\s*\{[^}]*background | .fact-box has a background
   css: \.fact-box\s*\{[^}]*padding | .fact-box has padding
   css: a:hover\s*\{ | Links change on :hover
   count: .fact-box 2 | Two paragraphs use the fact-box class

   --- solution-html ---
   <h1>Koalas</h1>
   <p>Koalas live in eucalyptus forests in eastern Australia.</p>
   <p class="fact-box">A koala sleeps for up to 20 hours a day.</p>
   <p class="fact-box">They eat about 500 g of leaves every day.</p>
   <p>Read more at the <a href="https://www.savethekoala.com">Australian Koala Foundation</a>.</p>

   --- solution-css ---
   body {
     font-family: Arial, sans-serif;
     background-color: #f0fdf4;
     line-height: 1.6;
   }

   h1 {
     color: #166534;
   }

   .fact-box {
     background-color: #dcfce7;
     padding: 12px;
     border-radius: 6px;
   }

   a:hover {
     color: #ca8a04;
   }

----

Debugging CSS
-------------

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Bug
     - Fix
   * - Nothing changes at all
     - Check the ``<link>`` path and file name. Did you save the CSS file?
   * - One rule does not work
     - Check for a missing ``;`` on the line **before**, or a missing ``}``.
   * - ``colour`` or ``centre`` does nothing
     - Use American spelling: ``color``, ``center``.
   * - A class does nothing
     - Did you forget the dot (``.box``)? Does the HTML say ``class="box"``?

.. tip::

   Use **Inspect** in your browser. The Styles panel shows which rules apply, and
   crosses out rules that lost the cascade.

----

Syntax summary
--------------

.. code-block:: css
   :class: no-copybutton

   selector {
     property: value;     /* each declaration ends with ; */
   }

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Selector
     - Selects
   * - ``p``
     - Every ``<p>``
   * - ``.name``
     - Elements with ``class="name"``
   * - ``#name``
     - The element with ``id="name"``
   * - ``h1, h2``
     - Both (comma)
   * - ``nav a``
     - ``<a>`` inside ``<nav>`` (space)
   * - ``a:hover``
     - When the mouse is over it

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Property
     - Example
   * - ``color``
     - ``color: #222;``
   * - ``background-color``
     - ``background-color: #fff8e7;``
   * - ``font-family``
     - ``font-family: "Nunito", Arial, sans-serif;``
   * - ``font-size``
     - ``font-size: 1.2rem;``
   * - ``font-weight``
     - ``font-weight: bold;``
   * - ``line-height``
     - ``line-height: 1.6;``
   * - ``text-align``
     - ``text-align: center;``
   * - ``text-decoration``
     - ``text-decoration: none;``
   * - ``border``
     - ``border: 2px solid navy;``
   * - ``border-radius``
     - ``border-radius: 8px;``

Link a stylesheet: ``<link rel="stylesheet" href="style.css">`` in the ``<head>``.

.. admonition:: Cheat sheets and reference

   * :download:`CSS cheat sheet (Word) <cheat_sheets/css_cheat_sheet.docx>`
   * Full tag and property lists with more examples: :doc:`web_ref_css`

----

Check your understanding
------------------------

.. classifying::
   :delimiter: =>
   :bins: Selector, Property, Value
   :instructions: Is each part of a CSS rule a selector, a property or a value?

   h1 => Selector
   .highlight => Selector
   #footer => Selector
   color => Property
   font-size => Property
   background-color => Property
   navy => Value
   24px => Value
   #2e7d32 => Value

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      Which line links a stylesheet called ``style.css``?

      [x] ``<link rel="stylesheet" href="style.css">`` | Yes.
      [ ] ``<style src="style.css">`` | Not correct.
      [ ] ``<a href="style.css">`` | That makes a link people click.
      [ ] ``<css>style.css</css>`` | Not a real tag.

   .. multichoice::

      Which selector styles every element with ``class="card"``?

      [x] ``.card`` | Yes. A dot means class.
      [ ] ``#card`` | A hash means id.
      [ ] ``card`` | That would look for a ``<card>`` element.
      [ ] ``*card`` | Not correct.

   .. multichoice::

      Why doesn't ``text-align: centre;`` work?

      [x] CSS uses American spelling, so it must be ``center`` | Yes.
      [ ] ``text-align`` is not a property | It is.
      [ ] It needs to be in capitals | No.
      [ ] It only works on images | No.

   .. multichoice::

      What must end each declaration in CSS?

      [x] A semicolon ``;`` | Yes.
      [ ] A full stop | No.
      [ ] A comma | Commas separate selectors.
      [ ] A colon | The colon goes between property and value.

   .. multichoice::

      Two rules set the colour of the same paragraph. One uses ``p`` and the other uses ``.intro``. Which wins?

      [x] ``.intro``, because a class is more specific than an element | Yes.
      [ ] ``p``, because it is shorter | Length does not matter.
      [ ] Neither | One must win.
      [ ] Both mix together | Colours do not mix.

   .. multichoice::

      What does ``nav a`` select?

      [x] Links that are inside a ``<nav>`` | Yes. A space means "inside".
      [ ] Every ``<nav>`` and every link | That would be ``nav, a``.
      [ ] Only the first link | No.
      [ ] Nothing | It is a valid selector.

.. clozegroup::
   :show-instant-feedback:

   .. cloze:: text

      In a CSS rule the part that chooses the elements is the @@selector@@.
      In color: navy the word color is the @@property@@ and navy is the value.
      A class selector starts with a @@dot@@.
      An id selector starts with a @@hash@@.
      When rules disagree CSS uses the @@cascade@@ to decide which one wins.
