===========================
Lists, tables and media
===========================

.. admonition:: Learning intentions

   * Make bulleted and numbered lists
   * Show data in a table with headings
   * Embed video and audio
   * Use a simple form

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`Tag`: a keyword in angle brackets, such as <p>
   * :term:`Element`: an opening tag, its content and its closing tag
   * :term:`Attribute`: extra information in an opening tag, such as href="..."

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Read `Lists`_ and `Tables`_.
      #. Do `Tutorial: add to your fact page`_.
      #. Get every tick in `Practise in the playground`_.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Add a video or audio clip (`Video and audio`_).
      * Build `A simple form`_ with a label for every input.
      * Do `Activity: read the code, sketch the page`_, then swap codes with a partner.

----

Lists
-----

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Code
     - Result
   * - .. code-block:: html

          <ul>
            <li>Apples</li>
            <li>Bananas</li>
            <li>Mangoes</li>
          </ul>

     - **Unordered list** (bullets). Use when order does not matter.

       * Apples
       * Bananas
       * Mangoes
   * - .. code-block:: html

          <ol>
            <li>Open Photoshop</li>
            <li>Make the frames</li>
            <li>Export the GIF</li>
          </ol>

     - **Ordered list** (numbers). Use for steps or rankings.

       1. Open Photoshop
       2. Make the frames
       3. Export the GIF

* ``<ul>`` = unordered list, ``<ol>`` = ordered list
* ``<li>`` = list item. Every item goes in its own ``<li>``.
* Lists can be **nested**: put a whole ``<ul>`` inside an ``<li>``.

.. note::

   Website **navigation menus** are usually lists of links. You will style one in
   :doc:`web_07_layout_flexbox`.

   .. code-block:: html

      <nav>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="gallery.html">Gallery</a></li>
        </ul>
      </nav>

----

Tables
------

Tables are for **data** that has rows and columns, such as a timetable or
results. (Do not use tables to lay out a whole page. That is CSS's job.)

.. code-block:: html

   <table>
     <caption>Australian capital cities</caption>
     <thead>
       <tr>
         <th>City</th>
         <th>State or territory</th>
       </tr>
     </thead>
     <tbody>
       <tr>
         <td>Melbourne</td>
         <td>Victoria</td>
       </tr>
       <tr>
         <td>Darwin</td>
         <td>Northern Territory</td>
       </tr>
     </tbody>
   </table>

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Tag
     - Meaning
   * - ``<table>``
     - The whole table
   * - ``<caption>``
     - A title for the table (helps screen readers)
   * - ``<thead>`` / ``<tbody>``
     - The heading part and the body part
   * - ``<tr>``
     - A table **row**
   * - ``<th>``
     - A **heading** cell (bold and centred by default)
   * - ``<td>``
     - A **data** cell

----

Video and audio
---------------

Your own video or audio file:

.. code-block:: html

   <video src="media/my_animation.mp4" controls width="640"></video>

   <audio src="media/theme.mp3" controls></audio>

``controls`` shows the play, pause and volume buttons. Use **MP4** for video and
**MP3** for audio, as all browsers can play them.

A YouTube video: click **Share > Embed** under the video and copy the
``<iframe>`` code into your page.

.. code-block:: html
   :class: no-copybutton

   <iframe width="560" height="315"
           src="https://www.youtube.com/embed/VIDEO_ID"
           title="Video about stop motion animation"
           allowfullscreen></iframe>

.. warning::

   Do not set videos to play automatically with sound. Visitors find it annoying,
   and it is an accessibility problem.

----

A simple form
-------------

Forms collect information. In this course your forms will not send data
anywhere, but they show you how forms are built.

.. code-block:: html

   <form>
     <label for="name">Your name</label>
     <input type="text" id="name" name="name" required>

     <label for="email">Email</label>
     <input type="email" id="email" name="email">

     <label for="message">Message</label>
     <textarea id="message" name="message" rows="4"></textarea>

     <button type="submit">Send</button>
   </form>

* Every ``<input>`` should have a ``<label>``. The label's ``for`` matches the
  input's ``id``. Clicking the label then puts the cursor in the box, and screen
  readers read the label out.
* ``type="email"`` checks the text looks like an email address.
* ``required`` means the box cannot be left empty.

----

Tutorial: add to your fact page
-------------------------------

Open your ``facts.html`` from the last lesson (or ``03_lists_tables`` in the kit)
and add:

#. An **unordered list** of at least four facts.
#. An **ordered list**, such as "Top 5 ..." or the steps to do something.
#. A **table** with a caption, a heading row and at least three data rows.
#. A short **video** (YouTube embed or your own file) with a ``title``.
#. A **navigation list** at the top linking ``index.html`` and ``facts.html``.

Practise in the playground
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. codeplayground:: Lists and a table
   :editor-height: 300
   :height: 380

   --- task ---
   Add an **unordered list** of at least three pizza toppings, an **ordered
   list** of the steps to make a pizza, and finish the **table** so it has a
   heading row and at least three rows of data.

   --- html ---
   <h1>All about pizza</h1>

   <h2>Best toppings</h2>
   <!-- unordered list here -->

   <h2>How to make one</h2>
   <!-- ordered list here -->

   <h2>Pizza prices</h2>
   <table>
     <caption>Prices at Luigi's</caption>
     <tr>
       <td>Margherita</td>
       <td>$12</td>
     </tr>
   </table>

   --- css ---
   table { border-collapse: collapse; }
   th, td { border: 1px solid #999; padding: 6px 12px; }
   th { background: #fde68a; }

   --- checks ---
   count: ul li 3 | An unordered list with at least three items
   count: ol li 3 | An ordered list with at least three steps
   html: table th | The table has heading cells (<th>)
   count: table tr 4 | The table has a heading row and at least three data rows

   --- solution-html ---
   <h1>All about pizza</h1>

   <h2>Best toppings</h2>
   <ul>
     <li>Mushroom</li>
     <li>Pineapple</li>
     <li>Basil</li>
   </ul>

   <h2>How to make one</h2>
   <ol>
     <li>Roll out the dough</li>
     <li>Spread the sauce</li>
     <li>Add cheese and toppings</li>
     <li>Bake for 12 minutes</li>
   </ol>

   <h2>Pizza prices</h2>
   <table>
     <caption>Prices at Luigi's</caption>
     <tr>
       <th>Pizza</th>
       <th>Price</th>
     </tr>
     <tr>
       <td>Margherita</td>
       <td>$12</td>
     </tr>
     <tr>
       <td>Hawaiian</td>
       <td>$14</td>
     </tr>
     <tr>
       <td>Supreme</td>
       <td>$16</td>
     </tr>
   </table>

----

More examples
-------------

A table cell that spans columns, and a heading for each row:

.. code-block:: html

   <table>
     <caption>Weekly practice</caption>
     <tr>
       <th scope="col">Day</th>
       <th scope="col">Morning</th>
       <th scope="col">Afternoon</th>
     </tr>
     <tr>
       <th scope="row">Monday</th>
       <td>Sketching</td>
       <td>Animation</td>
     </tr>
     <tr>
       <th scope="row">Saturday</th>
       <td colspan="2">Day off!</td>
     </tr>
   </table>

More form controls:

.. code-block:: html

   <label for="year">Year level</label>
   <select id="year" name="year">
     <option>Year 9</option>
     <option selected>Year 10</option>
   </select>

   <fieldset>
     <legend>Favourite unit</legend>
     <input type="radio" id="anim" name="unit"> <label for="anim">Animation</label>
     <input type="radio" id="web" name="unit"> <label for="web">Web design</label>
   </fieldset>

   <input type="checkbox" id="news"> <label for="news">Send me updates</label>

   <label for="colour">Pick a colour</label>
   <input type="color" id="colour">

Radio buttons with the same ``name`` let the user pick only **one**.

----

Activity: read the code, sketch the page
----------------------------------------

Web designers can picture a page just by reading its HTML. Exams often test this:
you are given some code and asked to **sketch** the page it makes.

**How to sketch a page from code**

#. Draw a box for the browser window. Write the ``<title>`` text on a tab at the top.
#. Work down the ``<body>`` one element at a time. Things appear in the same
   order as the code.
#. Make ``<h1>`` the biggest and boldest text, ``<h2>`` a bit smaller, and
   ``<p>`` normal size.
#. Draw a dot for each ``<li>`` in a ``<ul>``, and a number for each one in an
   ``<ol>``.
#. Draw a ``<table>`` as a grid, with the ``<th>`` cells in bold.
#. Underline links and label them "blue link". Draw images as a box with a cross
   and write the file name or alt text in it.
#. Label anything you cannot draw, such as colours: "red text", "navy background".

**Your turn.** Read the code below. Sketch the page on paper **before** you press
**Run**. Then run it and mark your sketch: one tick for each element that is in the
right place and the right size.

.. codeplayground:: Sketch it first
   :editor-height: 330

   --- task ---
   Sketch the page on paper first. Then press **Run** and compare. Did you get the
   order, the heading sizes, the bullets, the table and the link right?

   --- html ---
   <h1>Harbour Swim School</h1>
   <p>Learn to swim in our warm indoor pool.</p>

   <h2>Classes</h2>
   <ul>
     <li>Babies and toddlers</li>
     <li>Kids learn to swim</li>
     <li>Adult lessons</li>
   </ul>

   <h2>Timetable</h2>
   <table border="1">
     <tr><th>Class</th><th>Day</th><th>Time</th></tr>
     <tr><td>Kids</td><td>Tuesday</td><td>4 pm</td></tr>
     <tr><td>Adults</td><td>Thursday</td><td>7 pm</td></tr>
   </table>

   <p><a href="contact.html">Book a free trial lesson</a></p>

.. dropdown:: What a full-mark sketch shows

   * The big heading **Harbour Swim School** at the top, with the sentence under it.
   * A smaller heading **Classes**, then three lines with a bullet point each.
   * A smaller heading **Timetable**, then a grid of 3 columns and 3 rows, with
     **Class**, **Day** and **Time** in bold on the top row.
   * The words **Book a free trial lesson** underlined as a link at the bottom.

   Common mistakes: putting the list items side by side (they stack), drawing
   the ``<th>`` row the same as the others (it is bold), and forgetting that
   headings, paragraphs, lists and tables each start on a new line, while a link
   sits inside the line of text around it.

.. admonition:: What happens to broken code?
   :class: hint

   Browsers try hard to show *something*. If a closing tag is missing, the
   browser guesses where the element ends, so text can come out bold or huge by
   mistake. If a tag is spelt wrong, such as ``<hl>``, the browser ignores the
   tag and shows the text as plain words. In a sketch question, look for these
   mistakes and show their effect.

----

Syntax summary
--------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Tag
     - Use
   * - ``<ul>`` / ``<ol>`` / ``<li>``
     - Bulleted list / numbered list / list item
   * - ``<ol start="5">``, ``<ol reversed>``
     - Start at 5 / count down
   * - ``<table>``, ``<caption>``
     - Table and its title
   * - ``<thead>``, ``<tbody>``
     - Heading rows, body rows
   * - ``<tr>``, ``<th>``, ``<td>``
     - Row, heading cell, data cell
   * - ``colspan="2"`` / ``rowspan="2"``
     - Cell spans 2 columns / 2 rows
   * - ``<video src="" controls>``
     - Video with controls
   * - ``<audio src="" controls>``
     - Audio with controls
   * - ``<iframe src="">``
     - Embed (YouTube, maps)
   * - ``<form>``, ``<label for="">``
     - Form; label linked to an ``id``
   * - ``<input type="...">``
     - ``text``, ``email``, ``number``, ``date``, ``color``, ``range``,
       ``checkbox``, ``radio``
   * - ``<select>`` + ``<option>``
     - Drop-down list
   * - ``<textarea>``, ``<button>``
     - Multi-line text box, button

.. admonition:: Cheat sheets and reference

   * :download:`HTML cheat sheet (Word) <cheat_sheets/html_cheat_sheet.docx>`
   * Full tag and property lists with more examples: :doc:`web_ref_html`

----

Check your understanding
------------------------

.. classifying::
   :delimiter: =>
   :instructions: Which list type suits each content?

   Steps to export a GIF => Ordered list
   Top 10 songs of the year => Ordered list
   A recipe method => Ordered list
   Things to pack for camp => Unordered list
   Links in a navigation menu => Unordered list
   Fun facts about echidnas => Unordered list

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      Which tag makes a numbered list?

      [x] ``<ol>`` | Yes. Ordered list.
      [ ] ``<ul>`` | That makes bullets.
      [ ] ``<li>`` | That is one item.
      [ ] ``<nl>`` | Not a real tag.

   .. multichoice::

      Which tag makes one **row** in a table?

      [ ] ``<td>`` | That is one cell.
      [x] ``<tr>`` | Yes. Table row.
      [ ] ``<th>`` | That is a heading cell.
      [ ] ``<row>`` | Not a real tag.

   .. multichoice::

      What does the ``controls`` attribute do on a video?

      [x] Shows play, pause and volume buttons | Yes.
      [ ] Makes the video play automatically | That is ``autoplay``.
      [ ] Makes the video loop | That is ``loop``.
      [ ] Hides the video | No.

   .. multichoice::

      How does a ``<label>`` connect to its ``<input>``?

      [x] The label's ``for`` matches the input's ``id`` | Yes.
      [ ] The label goes after ``</form>`` | No.
      [ ] They are always connected automatically | Only if ``for`` and ``id`` match, or the input is inside the label.
      [ ] With an ``href`` | No.

   .. multichoice::

      When should you use an HTML table?

      [x] For data in rows and columns, like a timetable | Yes.
      [ ] To lay out a whole page | Use CSS for layout.
      [ ] To make text bold | Use ``<strong>``.
      [ ] For every image | No.
