============================
Teacher notes: web design
============================

Unit length: 8 weeks (about 24 periods). See :doc:`teacher_index` for the
timing assumptions. Most web lessons take two periods: one to learn and try the
playground, one to add the new skill to the student's own fact page or site.

.. list-table::
   :header-rows: 1
   :widths: 50 15 35

   * - Lesson
     - Periods
     - Must finish in class
   * - :doc:`/web_design/web_01_how_the_web_works`
     - 1
     - Folder and VS Code/Adobe DreamWeaver set up; Inspect "Try it"
   * - :doc:`/web_design/web_02_first_page`
     - 2
     - "About me" page (period 1); bug hunt (period 2)
   * - :doc:`/web_design/web_03_text_links_images`
     - 2
     - Fact page with a link, a picture and alt text
   * - :doc:`/web_design/web_04_lists_tables`
     - 2
     - A list and a table added to the fact page
   * - :doc:`/web_design/web_05_css_basics`
     - 2
     - Fact page linked to ``style.css`` and styled
   * - :doc:`/web_design/web_06_box_model`
     - 2
     - Profile cards
   * - :doc:`/web_design/web_07_layout_flexbox`
     - 2
     - Navigation bar and a row of cards
   * - :doc:`/web_design/web_08_responsive_accessibility`
     - 2
     - Media query working at 375 px; accessibility checklist
   * - :doc:`/web_design/web_09_ux_design`
     - 1
     - Website evaluation; site map started
   * - :doc:`/web_design/web_10_javascript`
     - 2
     - Dark mode button (period 1); gallery and bug hunt (period 2)
   * - :doc:`/web_design/web_11_portfolio_assessment`
     - 6
     - Design folio approved (period 1), build (periods 2 to 4), testing
       (period 5), evaluation (period 6)

.. tip::

   Students lose more time to **files in the wrong folder** than to any coding
   problem. In lesson 1, check every student's folder before they leave. In
   lesson 3, check that images are inside ``images/`` and that file names are
   lower case with no spaces.

----

1. How the web works
--------------------

**Timing.** One period. Spend no more than 20 minutes on the theory: the setup
must be finished, or lesson 2 starts with ten students who cannot save a file.

Answer key
~~~~~~~~~~

**Try it (Inspect).** The heading changes to the student's name, then goes back
when the page is refreshed. The point to draw out: Inspect changes only the copy
in *your* browser. The real page lives on the server, which sends a fresh copy
on refresh. Nobody has "hacked" the news site.

**Three languages.** HTML is the content and structure (the walls, rooms and
doors of a house), CSS is the presentation (the paint, carpet and furniture) and
JavaScript is the behaviour (the electricity: lights and doorbell).

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - The internet and the web are the same thing.
     - The internet is the network of connected computers. The web is one
       service that runs on it, like email or online games.
   * - Editing a page in Inspect changes the website for everyone.
     - The change is only in your browser's copy. Refresh and it is gone.
   * - Websites are stored "in the browser".
     - The files sit on a server. The browser asks for them, then draws them.

----

2. Your first web page
----------------------

**Timing.** Period 1: tags, structure, nesting and the "About me" tutorial.
Period 2: the bug hunt, more text tags and the quiz.

Answer key
~~~~~~~~~~

**Bug hunt (three bugs).** The playground ticks each fix and has a solution
button.

#. ``<hl>`` (letter L) should be ``<h1>`` (number one).
#. ``<h2>Breakfast`` is never closed, so the paragraph is swallowed into the
   heading. Add ``</h2>``.
#. ``<pp>`` is not a tag. Change it to ``<p>`` and ``</p>``.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - Headings are chosen by size (``<h3>`` because it "looks right").
     - Headings show the outline of the page. Use them in order and change the
       size with CSS later.
   * - If the browser shows the page, the HTML is correct.
     - Browsers guess and hide many mistakes. Show the bug hunt page *before* it
       is fixed: it still displays.
   * - Spaces and blank lines in the code show on the page.
     - The browser joins spaces together. A new paragraph needs a new ``<p>``.
   * - The file can be called anything.
     - The home page must be ``index.html``, all in lower case.

----

3. Links and images
-------------------

**Timing.** Two periods. Teach file paths with the folder diagram on the board,
then have students say each path out loud before they type it.

Answer key
~~~~~~~~~~

**File paths** (the table on the page is the key). For the folder in the lesson:

* ``index.html`` to ``about.html``: ``about.html``
* ``index.html`` to the dog photo: ``images/dog.jpg``
* ``projects/gif.html`` to the home page: ``../index.html``
* ``projects/gif.html`` to the dog photo: ``../images/dog.jpg``

**Alt text.** Good alt text says what the picture *shows* and why it matters on
this page, in one sentence. It does not start with "image of". A decorative
picture gets ``alt=""``.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - A path like ``C:/Users/sam/Desktop/dog.jpg`` is fine because it works.
     - It works only on that computer. Move the folder to a USB or another
       laptop and it breaks.
   * - ``Dog.JPG`` and ``dog.jpg`` are the same file.
     - On Windows they are. On most web servers they are not, so the picture
       breaks once the site is online. Use lower case for every file name.
   * - Alt text is for search engines.
     - It is read aloud by screen readers, and it shows when the picture fails
       to load.
   * - ``../`` means "the same folder".
     - It means "go **up** one folder".

----

4. Lists, tables and media
--------------------------

**Timing.** Period 1: lists and tables. Period 2: video, audio and the form,
then add them to the fact page.

Answer key
~~~~~~~~~~

**Table.** Look for ``<th>`` in the first row (headings), ``<td>`` in the rest,
and every row (``<tr>``) with the same number of cells.

**Form.** Each ``<input>`` has a ``<label>`` whose ``for`` matches the input's
``id``. Make sure students know the form does not send anything: that needs a
server, which is beyond this course.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - A table is a good way to lay out a page.
     - Tables are for data with rows and columns. Layout is done with CSS
       (flexbox, lesson 7).
   * - ``<ul>`` and ``<ol>`` hold text directly.
     - Every item goes inside its own ``<li>``.
   * - Any video file will play in every browser.
     - Use MP4 for video and MP3 for audio. Big video files make the site slow,
       so keep clips short.

----

5. CSS basics
-------------

**Timing.** Period 1: rules, linking a stylesheet, text and colour. Period 2:
classes and ids, the cascade and styling the fact page. Leave Google Fonts and
colour variables for students who finish early.

Answer key
~~~~~~~~~~

**Debugging CSS.** The table on the page is the key. In order of how often it
happens in class:

#. The ``<link>`` path or file name is wrong, or the CSS file was not saved.
#. A missing ``;`` on the line *before* the rule that "does not work".
#. Australian spelling in CSS: ``colour`` and ``centre`` do nothing. CSS uses
   ``color`` and ``center``.
#. The class selector is missing its dot.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - CSS is a spelling mistake if it says ``color``.
     - Code uses American spelling. Write "colour" in the page text and
       ``color`` in the code.
   * - A class and an id are the same.
     - An id is used **once** on a page. A class can be used on many elements.
   * - The last rule always wins.
     - Only when the selectors are equally specific. Open Inspect: the Styles
       panel crosses out the rule that lost.
   * - Styles belong in the HTML with ``style="..."``.
     - One external stylesheet changes every page at once. The assessment
       requires it.

----

6. The box model
----------------

**Timing.** Two periods. Draw the four layers on the board as a framed picture:
the picture is the content, the mat is the padding, the frame is the border and
the wall space is the margin.

Answer key
~~~~~~~~~~

**Box sizing.** Without ``box-sizing: border-box``, a ``300px`` box with
``20px`` padding and a ``3px`` border is 300 + 20 + 20 + 3 + 3 = **346 px**
wide. With it, the box is 300 px.

**Profile card.** The playground checks a card ``280px`` wide. Look for padding
inside the card, a margin between cards and ``margin: 0 auto`` on the page
wrapper to centre it.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - Padding and margin are the same.
     - Padding is space *inside* the border, and it shows the background colour.
       Margin is space *outside*.
   * - ``padding: 10px 20px`` sets top and left.
     - Two values mean top and bottom first, then left and right.
   * - A width on a link (``<a>``) or ``<span>`` should work.
     - They are inline elements. Give them ``display: inline-block`` or
       ``display: block`` first.

----

7. Page layout: semantic HTML and flexbox
-----------------------------------------

**Timing.** Period 1: semantic elements and the navigation bar. Period 2: the
row of cards and the playground. CSS grid is a "going further" section and is
not assessed.

Answer key
~~~~~~~~~~

**Tutorial questions.**

#. When the window gets narrow, the cards drop onto a new line because of
   ``flex-wrap: wrap``.
#. With ``justify-content: center`` the name and menu bunch together in the
   middle of the header instead of being pushed to each side.
#. The footer text is centred with ``text-align: center``.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - ``display: flex`` goes on each card.
     - It goes on the **parent** (the container). The children become the flex
       items.
   * - ``<div>`` and ``<section>`` are the same, so it does not matter.
     - They look the same, but screen readers and search engines use semantic
       elements to understand the page.
   * - ``justify-content`` and ``align-items`` do the same job.
     - In a row, ``justify-content`` works left to right and ``align-items``
       works top to bottom.

----

8. Responsive design and accessibility
--------------------------------------

**Timing.** Period 1: the viewport tag, flexible images and the media query
playground. Period 2: the accessibility checklist and contrast checks on the
student's own page.

Answer key
~~~~~~~~~~

**Make it work on a phone.** Two fixes: ``img { max-width: 100%; }`` and a
``@media (max-width: 600px)`` rule that changes the column row to
``flex-direction: column``.

**Contrast.** Normal text needs at least **4.5 : 1**. Testing sizes are 375 px
(phone), 768 px (tablet) and a full desktop window.

**Test your fact page.** Five specific tests with an expected result, an
actual result and a fix where needed. Check that "actual result" records what
happened, not "worked". A test like "check the colours" is too vague.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - Responsive means making a separate phone website.
     - It is one site whose layout changes with the screen width.
   * - The media query can go anywhere in the CSS.
     - Put it at the **end** of the file. If it comes first, the normal rules
       after it win the cascade.
   * - Accessibility is only for people who are blind.
     - It also helps people with low vision, colour blindness, a broken mouse,
       a slow connection or a phone in bright sun.

----

9. UX and UI design: planning a website
---------------------------------------

**Timing.** One period. The website evaluation takes 20 minutes. Students
should leave with a first site map for their portfolio.

Answer key
~~~~~~~~~~

**Activity: evaluate a real website.** There is no single answer. A strong
response:

* names a specific audience and what they want, not "everyone";
* gives a click count for the task and names the step that was confusing;
* links each UI choice to the audience ("bright colours and big buttons suit
  young children");
* says what changed on the phone (for example, the menu or the columns
  stacked);
* gives two improvements that are specific and testable ("move the opening
  hours onto the home page", not "make it better").

**Design criteria.** A criterion is testable if a classmate could check it and
say yes or no, for example "A new user can reach any page from the home page in
2 clicks or fewer".

**Start your style guide.** Three to five colours, each with a job and a hex
code; every text colour checked for 4.5 : 1 against its background; two fonts
with sizes; a button style with a hover state; one rule each for images and
spacing. The example's ratios (11.56, 6.22 and 4.59 to 1) were calculated with
the same formula as the contrast checker.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - UX and UI are the same.
     - UI is how it looks. UX is how it feels to use, including whether you can
       finish your task.
   * - A wireframe should look like the finished page.
     - It is boxes and labels only: no colours or real pictures. It is quick so
       ideas can be compared.
   * - "It looks good" is a design criterion.
     - It cannot be tested. "All text passes a 4.5 : 1 contrast check" can.

----

10. Adding interactivity with JavaScript
----------------------------------------

**Timing.** Period 1: building blocks, events and the dark mode button. Period
2: the gallery, debugging and the bug hunt. The extension challenges are for
fast finishers.

Answer key
~~~~~~~~~~

**Bug hunt: fix the greeting (three bugs).** The playground ticks each fix and
has a solution button.

#. ``#greet-buton`` should be ``#greet-button``. Until this is fixed the
   console says ``Cannot read properties of null``.
#. ``addEventListner`` should be ``addEventListener``.
#. ``sayhello`` should be ``sayHello`` (capital H). The console says
   ``sayhello is not defined``.

The solution also adds a ``;`` after ``console.log("Greeting shown")``. That is
tidy, but it is not one of the three bugs: the code runs without it.

**Script position.** The best place for ``<script src="script.js"></script>``
is at the end of the ``<body>``, so the elements exist before the script looks
for them.

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - JavaScript and Java are the same language.
     - They are different languages with a similar name.
   * - ``themebutton`` and ``themeButton`` are the same.
     - JavaScript is case sensitive. One wrong capital is a new, undefined name.
   * - ``sayHello()`` and ``sayHello`` mean the same in an event listener.
     - ``sayHello()`` runs the function straight away. ``sayHello`` hands it
       over to run on each click.
   * - If nothing happens, the code is broken everywhere.
     - Open the Console. The red message gives the line number of the first
       problem.

----

11. Assessment: website portfolio
---------------------------------

**Timing.** Six periods.

* **Period 1:** design criteria, site map, wireframes and style guide (plus the
  design brief document for Option B). Approve the folio before students start
  building. Option B may need an extra period for the brief.
* **Periods 2 to 4:** build. Check at the end of period 2 that all the pages
  exist and link to each other, even if they are empty.
* **Period 5:** testing table, including the 375 px check and testing by a
  classmate.
* **Period 6:** evaluation.

Requirements check
~~~~~~~~~~~~~~~~~~

Use this list when you mark. It matches the requirements on the task page.

* **Option A:** at least **4 pages**: ``index.html``, About, Animation and
  Graphic design. **Option B:** at least **3 pages** that suit the client, plus
  the design brief document (client, audience, purpose and user activities,
  features, colour scheme with reasons, labelled layout sketch).
* Semantic elements, headings in order, a list and a table or form.
* The **same navigation** on every page, and every link works.
* Media: pictures with alt text, plus a video or audio clip. Option A shows the
  student's GIFs and posts with captions; Option B includes at least one animated
  GIF.
* If the template was used, at least six visible changes from it.
* **One external stylesheet** with a flexbox layout.
* At least one **media query**. The site works at 375 px with no sideways
  scrolling.
* **One JavaScript feature** that works.
* The accessibility checklist from lesson 8, including 4.5 : 1 contrast.
* Credits for anything the student did not make.

Marking notes
~~~~~~~~~~~~~

* **Open the zip on another computer** before marking. Broken pictures almost
  always mean a computer path (``C:/...``) or a capital letter in a file name.
* For **Proficient** in JavaScript, the feature must work fully *and* use a
  reusable function. A tutorial feature (dark mode or the gallery) is fine if it
  works fully on the student's own site and fits its design.
* The evaluation question on content, structure and presentation is answered
  well by a concrete example, such as "I changed the brand colour once in
  ``style.css`` and every page updated".

Common misconceptions
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Students think...
     - Help them see...
   * - Testing means "I looked at it and it worked".
     - A test has an expected result and an actual result, and someone else
       tries it too.
   * - The zip only needs the HTML files.
     - It needs the whole folder: HTML, CSS, JavaScript and the images folder.
   * - More pages and effects get more marks.
     - The rubric rewards meeting the criteria and explaining choices, not
       size.
