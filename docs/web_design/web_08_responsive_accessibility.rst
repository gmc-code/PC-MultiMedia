====================================
Responsive design and accessibility
====================================

.. admonition:: Learning intentions

   * Explain why websites must work on phones, tablets and computers
   * Use media queries to change a layout on small screens
   * Make images flexible
   * Check a page for accessibility problems

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`Responsive design`: a website that works on any screen size
   * :term:`Media query`: a CSS rule for certain screen sizes
   * :term:`Accessibility`: making websites that everyone can use
   * :term:`Alt text`: a short description of an image for screen readers
   * :term:`Contrast ratio`: how readable text is on its background

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Read `The three things you need`_.
      #. Get every tick in `Practise in the playground`_.
      #. Do `Tutorial: make your layout responsive`_, and check it at 375 px.
      #. Go through the `Accessibility checklist`_ for your page.
      #. Write and run five tests (`Writing a testing table`_).
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Check every colour pair on your site in `Check your colour contrast`_.
      * Try to use your whole site with only the keyboard (Tab and Enter). Fix anything you cannot reach.

----

Responsive design
-----------------

More than half of web visits come from phones. A **responsive** website changes
its layout to fit any screen size.

.. figure:: images/responsive.svg
   :width: 100%
   :alt: The same website on a desktop with three cards in a row, a tablet with two, and a phone with the cards stacked in one column

   One website, three screen sizes.

The three things you need
~~~~~~~~~~~~~~~~~~~~~~~~~

**1. The viewport tag** (already in your page skeleton):

.. code-block:: html

   <meta name="viewport" content="width=device-width, initial-scale=1.0">

Without it, phones pretend to be a big screen and shrink the whole page.

**2. Flexible images**:

.. code-block:: css

   img {
     max-width: 100%;   /* never wider than the box it is in */
     height: auto;      /* keep the shape */
   }

**3. Media queries**: CSS that only applies when the screen is a certain size.

.. code-block:: css

   /* Normal styles for all screens */
   nav ul {
     display: flex;
     gap: 25px;
   }

   /* Only when the screen is 600px wide or less */
   @media (max-width: 600px) {
     header {
       flex-direction: column;   /* stack the logo above the menu */
     }

     nav ul {
       flex-direction: column;
       gap: 10px;
       text-align: center;
     }

     h1 {
       font-size: 1.8rem;
     }
   }

A **breakpoint** is the width where the layout changes. Common breakpoints are
about **600px** (phones) and **900px** (tablets).

Testing on different sizes
~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Open your page and press **F12** (or right-click > **Inspect**).
#. Click the **Toggle device toolbar** icon (a phone and tablet) or press
   **Ctrl + Shift + M**.
#. Choose a phone from the list at the top, or drag the edge of the page to change
   the width.

Practise in the playground
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. codeplayground:: Make it work on a phone
   :open: css
   :editor-height: 280
   :height: 420

   --- task ---
   Press **Phone** above the preview. The page is too wide and the picture
   spills out. Fix it: make images flexible with ``max-width: 100%;``, then add
   a ``@media (max-width: 600px)`` rule that stacks the two columns
   (``flex-direction: column;``). Check it at **Phone**, **Tablet** and
   **Full** width.

   --- html ---
   <h1>Riverbend Garden</h1>
   <div class="columns">
     <div class="column">
       <img src="images/photo.svg" alt="Green hills under a sunny sky">
     </div>
     <div class="column">
       <h2>Open day</h2>
       <p>Join us on Saturday at 10am for tours, plant sales and a sausage sizzle.</p>
     </div>
   </div>

   --- css ---
   body { font-family: Arial, sans-serif; margin: 20px; }

   .columns {
     display: flex;
     gap: 20px;
   }

   .column {
     flex: 1;
   }

   --- checks ---
   css: img\s*\{[^}]*max-width\s*:\s*100% | Images can shrink (max-width: 100%)
   css: @media\s*\(\s*max-width\s*:\s*\d+px\s*\) | There is a media query for small screens
   css: @media[^{]*\{[\s\S]*flex-direction\s*:\s*column | Inside the media query, the columns stack

   --- solution-css ---
   body { font-family: Arial, sans-serif; margin: 20px; }

   img {
     max-width: 100%;
     height: auto;
   }

   .columns {
     display: flex;
     gap: 20px;
   }

   .column {
     flex: 1;
   }

   @media (max-width: 600px) {
     .columns {
       flex-direction: column;
     }
   }

----

Accessibility
-------------

**Accessibility** means making websites everyone can use, including people who:

* are blind or have low vision and use a **screen reader** or zoom
* are colour blind
* are deaf or hard of hearing
* cannot use a mouse and use only a **keyboard**
* have learning or reading difficulties

The international guidelines are called the **Web Content Accessibility
Guidelines (WCAG)**. Australian government websites are expected to follow them.

Accessibility checklist
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Check
     - How
   * - **Alt text** on every image
     - Describe meaningful images. Use ``alt=""`` for decoration.
   * - **Headings in order**
     - One ``<h1>``, then ``<h2>``, ``<h3>``... Do not skip levels just to get a
       smaller size.
   * - **Colour contrast**
     - Normal text needs a contrast ratio of at least **4.5 : 1** with its
       background. Check with the contrast checker below, or the
       `WebAIM Contrast Checker <https://webaim.org/resources/contrastchecker/>`_.
   * - **Do not rely on colour alone**
     - "Required fields are in red" fails for colour-blind users. Add a ``*`` or
       the word "required" too.
   * - **Meaningful link text**
     - Not "click here".
   * - **Keyboard works**
     - Press **Tab** to move through links and buttons. Can you see where you are?
       Can you reach everything?
   * - **Labels on form inputs**
     - Every input has a ``<label>``.
   * - **Captions on video**
     - Turn on captions for YouTube videos, or add your own.
   * - **Language set**
     - ``<html lang="en-AU">``
   * - **Text can be resized**
     - Use ``rem`` for font sizes. Zoom to 200%: does the page still work?

Check your colour contrast
~~~~~~~~~~~~~~~~~~~~~~~~~~

Use this checker for your portfolio's text and background colours. You need the
ratios for your **style guide** and your **testing table**. Type the hex codes
from your CSS.

.. contrastchecker:: Check your website colours
   :text: #1f3b63
   :background: #ffffff
   :sample: Welcome to my portfolio

   #1f3b63 on #ffffff | Navy on white
   #ffffff on #1f3b63 | White on navy (header)
   #f9c80e on #1f3b63 | Yellow on navy (hover)
   #f9c80e on #ffffff | Yellow on white
   #8ab4f8 on #121212 | Dark mode link

.. admonition:: Try a screen reader

   Windows has a built-in screen reader called **Narrator** (**Windows + Ctrl +
   Enter** to turn it on and off). Turn it on, close your eyes and try to use
   your fact page. What was hard?

----

Tutorial: make your layout responsive
-------------------------------------

#. Open your page from the layout lesson (or ``07_responsive`` in the kit).
#. Add the flexible image rule.
#. Add a ``@media (max-width: 600px)`` block that stacks the header and the nav
   links, and makes the cards full width (``.card { flex: 1 1 100%; }``).
#. Test with the device toolbar at 375 px (a phone), 768 px (a tablet) and
   1280 px (a laptop).
#. Run the accessibility checklist above. Fix at least **two** problems.
#. Check your colours in the contrast checker above and record the ratios.

----

Writing a testing table
-----------------------

Testing means checking that your site works, **writing down the results** and
fixing the problems. "I looked at it and it was fine" is not a test. Every test
has four parts:

.. list-table::
   :header-rows: 1
   :widths: 30 30 20 20

   * - Test (what you do)
     - Expected result
     - Actual result
     - Fixed?
   * - View the page at 375 px in the device toolbar
     - No sideways scrolling; text is readable
     - The table was too wide
     - Yes: added ``max-width: 100%``
   * - Press **Tab** through the page
     - Every link and button can be reached and shows a focus outline
     - All reachable
     - Not needed
   * - Check the heading colour with the contrast checker
     - At least 4.5 : 1
     - 3.2 : 1
     - Yes: darker blue, now 7.1 : 1

A good test is **specific**: someone else could do exactly the same test and
get the same answer. "Check the colours" is too vague. "Check the heading colour
on the background with the contrast checker" is specific.

**User testing.** Ask a classmate to do a task on your site, such as "Find the
page about animation". Do not help them. Write down how long it took and where
they got stuck.

.. admonition:: Activity: test your fact page

   Copy the table and write **five** tests for your fact page. Include the 375 px
   view, the keyboard (**Tab**), the contrast of one text colour, every link,
   and every image. Run each test, record the actual result and fix anything
   that fails.

----

Syntax summary
--------------

.. code-block:: html
   :class: no-copybutton

   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <html lang="en-AU">

.. code-block:: css
   :class: no-copybutton

   img { max-width: 100%; height: auto; }      /* flexible images */

   @media (max-width: 600px) {                 /* phones */
     nav ul { flex-direction: column; }
   }

   @media (min-width: 900px) { ... }            /* laptops and wider */

   a:focus { outline: 3px solid gold; }         /* visible keyboard focus */

   @media (prefers-reduced-motion: reduce) {    /* user turned off animation */
     * { animation: none; transition: none; }
   }

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Accessibility code
     - Why
   * - ``alt="..."`` / ``alt=""``
     - Describe images / mark decoration
   * - ``<label for="id">``
     - Screen readers read the label
   * - ``<h1>`` then ``<h2>``...
     - Headings in order make a map of the page
   * - ``font-size`` in ``rem``
     - Text grows with the user's settings
   * - ``<track kind="captions">``
     - Captions on your own videos

.. admonition:: Cheat sheets and reference

   * :download:`CSS layout cheat sheet (Word) <cheat_sheets/css_layout_cheat_sheet.docx>`
   * :download:`HTML cheat sheet (Word) <cheat_sheets/html_cheat_sheet.docx>`
   * Full tag and property lists with more examples: :doc:`web_ref_css` and :doc:`web_ref_html`

----

Check your understanding
------------------------

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      What does a **media query** do?

      [x] Applies CSS only when the screen matches a condition, such as a maximum width | Yes.
      [ ] Plays a video | No.
      [ ] Searches for images | No.
      [ ] Links a stylesheet | That is ``<link>``.

   .. multichoice::

      Which CSS stops images from being wider than their container?

      [x] ``max-width: 100%;`` | Yes.
      [ ] ``width: 2000px;`` | That makes them huge.
      [ ] ``display: none;`` | That hides them.
      [ ] ``float: left;`` | No.

   .. multichoice::

      What is the minimum contrast ratio WCAG asks for normal-sized text?

      [ ] 1 : 1 | That is no contrast at all.
      [ ] 2 : 1 | Too low.
      [x] 4.5 : 1 | Yes.
      [ ] 21 : 1 | That is black on white, the maximum.

   .. multichoice::

      Which is an accessibility problem?

      [x] "Fields in red are required", with no other clue | Yes. Colour-blind users may not see the red.
      [ ] Using ``alt`` text on images | That helps.
      [ ] Headings in order | That helps.
      [ ] Labels on inputs | That helps.

   .. multichoice::

      How can you test a page without a mouse?

      [x] Press Tab to move through links and buttons | Yes.
      [ ] Press F5 | That refreshes.
      [ ] Zoom out | Not a keyboard test.
      [ ] You can't | You can.

   .. multichoice::

      What does the viewport ``<meta>`` tag do?

      [x] Makes the page fit the phone's real screen width | Yes.
      [ ] Adds a title to the tab | That is ``<title>``.
      [ ] Links the CSS | That is ``<link>``.
      [ ] Makes the page load faster | No.

.. clozegroup::
   :show-instant-feedback:

   .. cloze:: text

      A website that changes its layout to fit any screen is @@responsive@@.
      CSS that only works at certain screen sizes is written in a media @@query@@.
      The width where the layout changes is called a @@breakpoint@@.
      Making websites that everyone can use is called @@accessibility@@.
      A program that reads web pages aloud is a @@screen reader@@.
