====================
Web design revision
====================

Use this page to revise the whole unit.

Ready for the assessment? Go to `Check every learning intention`_. It has a self-check, questions for every lesson, a debugging challenge and practice exam questions with model answers.

Vocabulary flashcards
---------------------

.. flashcards:: Web design words
   :id: y10mm-web-vocab
   :shuffle:

   # How the web works
   Browser | The app that shows web pages, such as Chrome or Edge
   Web server | A computer that stores websites and sends them when asked
   URL | The full address of a web page
   DNS | Turns a domain name into an IP address
   HTTPS | The secure, encrypted way browsers and servers talk

   # HTML
   Tag | A keyword in angle brackets, such as <p>
   Element | An opening tag, its content and the closing tag together
   Attribute | Extra information inside an opening tag, such as href="about.html"
   Alt text | A description of an image for people who cannot see it
   Semantic element | An element whose name describes its purpose, such as <nav> or <footer>
   Relative path | A file path worked out from the current page, such as images/dog.jpg

   # CSS
   Selector | The part of a CSS rule that chooses which elements to style
   Property | What you are changing, such as color or font-size
   Class | A reusable name for styling elements, selected with a dot
   Box model | Content, padding, border and margin around every element
   Flexbox | A CSS layout tool for arranging items in a row or column
   Media query | CSS that only applies at certain screen sizes
   Cascade | The rules CSS uses to decide which style wins

   # Design and JavaScript
   UX | User experience: how easy and pleasant a site is to use
   UI | User interface: how a site looks
   Wireframe | A simple box sketch of a page layout
   DOM | The browser's model of the page as objects JavaScript can change
   Event | Something that happens, such as a click
   Accessibility | Making websites that everyone can use

Mixed quiz
----------

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:
   :num-questions: 10

   .. multichoice::

      Which language controls the **presentation** of a web page?

      [ ] HTML | HTML is content and structure.
      [x] CSS | Correct.
      [ ] JavaScript | JavaScript is behaviour.
      [ ] Python | Not used in the browser here.

   .. multichoice::

      Which tag makes a link?

      [x] ``<a>`` | Correct.
      [ ] ``<link>`` | That links a stylesheet.
      [ ] ``<href>`` | ``href`` is an attribute.
      [ ] ``<url>`` | Not a real tag.

   .. multichoice::

      Which selector means "the element with id ``logo``"?

      [x] ``#logo`` | Correct.
      [ ] ``.logo`` | That is a class.
      [ ] ``logo`` | That is an element name.
      [ ] ``*logo`` | Not valid.

   .. multichoice::

      In the box model, which layer is outside the border?

      [x] Margin | Correct.
      [ ] Padding | Padding is inside.
      [ ] Content | Content is in the middle.
      [ ] Outline | Not part of the box model we studied.

   .. multichoice::

      Which property turns on flexbox?

      [x] ``display: flex;`` | Correct.
      [ ] ``flex: on;`` | Not valid.
      [ ] ``layout: flex;`` | Not valid.
      [ ] ``position: flex;`` | Not valid.

   .. multichoice::

      Why does ``color: navy;`` work but ``colour: navy;`` does not?

      [x] CSS uses American spelling | Correct.
      [ ] Navy is not a colour | It is.
      [ ] The semicolon is wrong | It is fine.
      [ ] Capitals are needed | No.

   .. multichoice::

      Which is the best alt text?

      [x] ``alt="Animated GIF of a skateboard rolling across a sunset banner"`` | Correct.
      [ ] ``alt="gif"`` | Too vague.
      [ ] ``alt="banner_final_v3.gif"`` | A file name is not a description.
      [ ] No alt at all | Every image needs alt.

   .. multichoice::

      What does a media query like ``@media (max-width: 600px)`` do?

      [x] Applies CSS only when the screen is 600px wide or less | Correct.
      [ ] Limits images to 600px | Not exactly.
      [ ] Makes every page 600px wide | No.
      [ ] Plays media | No.

   .. multichoice::

      In JavaScript, what does ``addEventListener("click", showMenu)`` do?

      [x] Runs ``showMenu`` when the element is clicked | Correct.
      [ ] Runs ``showMenu`` straight away | Only when clicked.
      [ ] Creates a new button | No.
      [ ] Deletes the menu | No.

   .. multichoice::

      A wireframe shows...

      [x] where things go on a page, using simple boxes | Correct.
      [ ] the finished colours and photos | That is a mock-up.
      [ ] all the pages and links | That is a site map.
      [ ] the CSS code | No.

   .. multichoice::

      What should the home page file always be called?

      [x] ``index.html`` | Correct.
      [ ] ``home.html`` | Servers look for index.html.
      [ ] ``Index.HTML`` | Use lower case.
      [ ] ``main page.html`` | No spaces.

   .. multichoice::

      Which element should hold the main menu of links?

      [x] ``<nav>`` | Correct.
      [ ] ``<menu-bar>`` | Not a real element.
      [ ] ``<footer>`` | That is the bottom of the page.
      [ ] ``<aside>`` | That is side content.

Check every learning intention
------------------------------

This section checks **every learning intention** in the unit, lesson by lesson.
Each question has a tag such as :li:`3.2`. It means **lesson 3, learning
intention 2**. If you get a question wrong, go back to that lesson and re-read
that part.

Start with the self-check. Tick only the things you could do or explain
**without** looking at the notes. Then do the questions for the lessons you did
not tick.

.. checklist:: Web design: I can...
   :id: web-li-selfcheck
   :done: You ticked every learning intention. Do the exam-style questions and the debugging challenge at the bottom of this section to prove it.

   ## Lesson 1: How the web works
   1.1 Explain what happens when I visit a website
   1.2 Describe the jobs of HTML, CSS and JavaScript
   1.3 Explain why content, structure and presentation are kept separate
   1.4 Set up a folder and code editor for web design
   ## Lesson 2: My first web page
   2.1 Explain what tags, elements and attributes are
   2.2 Write the basic structure every HTML page needs
   2.3 Use headings and paragraphs
   2.4 Find and fix simple mistakes in HTML
   ## Lesson 3: Links and images
   3.1 Use attributes to give elements extra information
   3.2 Link to other pages on my site and to other websites
   3.3 Add images with useful alt text
   3.4 Use relative file paths correctly
   ## Lesson 4: Lists, tables and media
   4.1 Make bulleted and numbered lists
   4.2 Show data in a table with headings
   4.3 Embed video and audio
   4.4 Use a simple form
   ## Lesson 5: CSS basics
   5.1 Link a CSS file to an HTML page
   5.2 Write CSS rules with selectors, properties and values
   5.3 Style text, colours and backgrounds
   5.4 Use classes and ids to style particular elements
   ## Lesson 6: The box model
   6.1 Explain the four layers of the CSS box model
   6.2 Use padding, border and margin to space out elements
   6.3 Control width and centre content on the page
   6.4 Tell block elements and inline elements apart
   ## Lesson 7: Layout with semantic HTML and flexbox
   7.1 Use semantic elements to give a page a clear structure
   7.2 Use flexbox to place items in a row or column
   7.3 Build a navigation bar and a row of cards
   ## Lesson 8: Responsive design and accessibility
   8.1 Explain why websites must work on phones, tablets and computers
   8.2 Use media queries to change a layout on small screens
   8.3 Make images flexible
   8.4 Check a page for accessibility problems
   ## Lesson 9: UX and UI design
   9.1 Explain the difference between UX and UI
   9.2 Write design criteria for a website
   9.3 Draw a site map and wireframes
   9.4 Compare and evaluate different design ideas
   ## Lesson 10: JavaScript
   10.1 Link a JavaScript file to a page
   10.2 Use variables, functions and events
   10.3 Explain that page elements are objects with properties and methods
   10.4 Build a dark mode button and a clickable image gallery
   10.5 Use the browser console to find and fix errors

Lesson 1: How the web works
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_01_how_the_web_works`

:li:`1.1` Put the steps in order, from typing an address to seeing the page.

.. ordering:: text
   :no-indent:

   You type a web address or click a link
   A DNS server turns the domain name into an IP address
   Your browser sends a request to the web server
   The server sends back HTML, CSS, JavaScript and image files
   Your browser reads the files and draws the page

:li:`1.2` Which language does each job?

.. classifying::
   :delimiter: =>
   :bins: HTML, CSS, JavaScript

   Headings, paragraphs and images => HTML
   The content and structure of the page => HTML
   Colours, fonts and spacing => CSS
   Putting the menu in a row => CSS
   A button that switches on dark mode => JavaScript
   Showing a message when someone clicks => JavaScript

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`1.1` In ``https://www.example.com/gallery/photos.html``, what is ``www.example.com``?

      [x] The domain name | Yes.
      [ ] The protocol | The protocol is https.
      [ ] The folder | The folder is gallery.
      [ ] The file | The file is photos.html.

   .. multichoice::

      :li:`1.1` What does the padlock next to an ``https`` address mean?

      [x] The connection between the browser and the server is encrypted | Yes.
      [ ] The website is free of mistakes | It only means the connection is secure.
      [ ] The site cannot be changed | It is about the connection.
      [ ] You must log in | Not every https site needs a login.

   .. multichoice::

      :li:`1.3` Why is all the styling kept in one CSS file instead of inside each HTML page?

      [x] You can change the look of the whole site by editing one file | Yes. Content and presentation are kept separate.
      [ ] Browsers cannot read CSS inside HTML | They can, but it is harder to manage.
      [ ] It makes the HTML load slower | Keeping it separate helps.
      [ ] JavaScript needs it | It is about managing presentation.

   .. multichoice::

      :li:`1.4` Which file name follows the web naming rules?

      [ ] ``My Photo.JPG`` | No spaces and no capitals.
      [ ] ``About Us.html`` | No spaces and no capitals.
      [x] ``my_photo.jpg`` | Yes. Lower case, no spaces.
      [ ] ``Index.HTML`` | Use lower case: index.html.

Lesson 2: Your first web page
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_02_first_page`

:li:`2.2` Put the lines of a basic HTML page in order.

.. ordering:: html

   <!DOCTYPE html>
   <html lang="en-AU">
     <head>
       <title>My page</title>
     </head>
     <body>
       <h1>Hello</h1>
     </body>
   </html>

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`2.1` In ``<a href="about.html">About</a>``, what is ``href``?

      [x] An attribute | Yes. It gives the element extra information.
      [ ] A tag | The tag is a.
      [ ] The content | The content is About.
      [ ] A closing tag | The closing tag is </a>.

   .. multichoice::

      :li:`2.1` What is an **element**?

      [x] The opening tag, the content and the closing tag together | Yes.
      [ ] Only the opening tag | That is just the tag.
      [ ] A CSS rule | Elements are HTML.
      [ ] A picture | An image is one kind of element.

   .. multichoice::

      :li:`2.2` What does the text inside ``<title>`` control?

      [x] The text on the browser tab | Yes.
      [ ] The biggest heading on the page | That is h1.
      [ ] The file name | The file name is set when you save.
      [ ] The first paragraph | That is p.

   .. multichoice::

      :li:`2.3` How many ``<h1>`` headings should a page usually have?

      [x] One | Yes. Then use h2, h3 and so on in order.
      [ ] One for every paragraph | Use h2 and h3 for sections.
      [ ] None | Every page should have a main heading.
      [ ] Six | There are six heading levels, but usually one h1.

   .. multichoice::

      :li:`2.4` After ``<h1>Welcome`` the whole page has turned into a huge heading. What is the bug?

      [x] The closing tag ``</h1>`` is missing | Yes.
      [ ] The page needs more paragraphs | The heading is not closed.
      [ ] The CSS file is missing | This is an HTML mistake.
      [ ] ``h1`` should be ``hl`` | It is the other way around: h-one is correct.

Lesson 3: Links and images
~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_03_text_links_images`

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`3.1` :li:`3.2` Which link opens a website in a **new tab**?

      [x] ``<a href="https://www.abc.net.au" target="_blank">ABC</a>`` | Yes. target="_blank" opens a new tab.
      [ ] ``<a href="https://www.abc.net.au">ABC</a>`` | This opens in the same tab.
      [ ] ``<a src="https://www.abc.net.au">ABC</a>`` | Links use href, not src.
      [ ] ``<link href="https://www.abc.net.au">ABC</link>`` | The link tag is for stylesheets.

   .. multichoice::

      :li:`3.3` Which is the most useful alt text for a photo of a koala sleeping in a gum tree?

      [ ] ``alt="image"`` | This tells a screen reader user nothing.
      [ ] ``alt="koala.jpg"`` | A file name is not a description.
      [x] ``alt="A koala asleep in the fork of a gum tree"`` | Yes. Short and descriptive.
      [ ] ``alt=""`` | Empty alt is only for decoration. This photo has meaning.

   .. multichoice::

      :li:`3.4` From ``projects/gif.html``, what is the path to ``images/dog.jpg``?

      [ ] ``images/dog.jpg`` | That would look inside the projects folder.
      [x] ``../images/dog.jpg`` | Yes. ../ goes up one folder first.
      [ ] ``C:/Users/sam/my_site/images/dog.jpg`` | Never use a path to your own computer.
      [ ] ``/dog.jpg`` | The picture is inside the images folder.

   .. multichoice::

      :li:`3.4` An image works on your computer but is broken when your teacher opens the site. Which is the most likely cause?

      [x] The path points to your own computer, such as ``C:/Users/...`` | Yes. Use relative paths.
      [ ] The image has alt text | Alt text does not break images.
      [ ] The image is a PNG | PNG works everywhere.
      [ ] The page has a title | The title has nothing to do with images.

Lesson 4: Lists, tables and media
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_04_lists_tables`

:li:`4.1` :li:`4.2` :li:`4.4` Match each tag to what it is for.

.. classifying::
   :delimiter: =>
   :bins: Lists, Tables, Forms

   <ul> for a bulleted list => Lists
   <ol> for a numbered list => Lists
   <li> for one list item => Lists
   <th> for a heading cell => Tables
   <tr> for one row => Tables
   <td> for one data cell => Tables
   <label> to name an input box => Forms
   <input type="email"> to type an email address => Forms

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`4.1` You are listing the steps of a recipe in order. Which list should you use?

      [x] ``<ol>``, an ordered (numbered) list | Yes. The order matters.
      [ ] ``<ul>``, an unordered list | Use ul when the order does not matter.
      [ ] ``<table>`` | A table is for data in rows and columns.
      [ ] ``<p>`` with commas | A list is easier to read.

   .. multichoice::

      :li:`4.3` What does the ``controls`` attribute do in ``<video src="clip.mp4" controls>``?

      [x] Shows the play, pause and volume buttons | Yes.
      [ ] Makes the video play automatically | That is autoplay, which you should avoid.
      [ ] Loops the video | That is loop.
      [ ] Adds captions | Captions need a separate track.

   .. multichoice::

      :li:`4.3` Why should a YouTube ``<iframe>`` have a ``title`` attribute?

      [x] Screen readers read it, so people know what the video is | Yes.
      [ ] It makes the video bigger | Width and height do that.
      [ ] It starts the video | It does not start the video.
      [ ] YouTube needs it to load | The video loads without it.

   .. multichoice::

      :li:`4.4` In a form, how do you connect a ``<label>`` to its ``<input>``?

      [x] The label's ``for`` matches the input's ``id`` | Yes. Clicking the label then selects the box.
      [ ] Put the label after the form | Position does not connect them.
      [ ] Give them the same class | for and id connect them.
      [ ] Use ``required`` | required means the box cannot be empty.

Lesson 5: CSS basics
~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_05_css_basics`

:li:`5.2` Fill in the gaps about this CSS rule: ``h1 { color: navy; }``

.. clozegroup::
   :show-instant-feedback:

   .. cloze:: text

      In this rule, h1 is the @@selector@@, color is the @@property@@ and navy is the @@value@@. Each declaration ends with a @@semicolon@@.

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`5.1` Where does ``<link rel="stylesheet" href="style.css">`` go?

      [x] Inside the ``<head>`` | Yes.
      [ ] At the very end of the ``<body>`` | The script tag goes there; the stylesheet goes in the head.
      [ ] Inside ``style.css`` | It goes in the HTML file.
      [ ] Before ``<!DOCTYPE html>`` | Nothing goes before the doctype.

   .. multichoice::

      :li:`5.3` Which unit is best for font sizes because it respects the user's own settings?

      [x] ``rem`` | Yes. 1rem is the base font size, usually 16 px.
      [ ] ``px`` | Pixels are fixed.
      [ ] ``vw`` | vw depends on the window width.
      [ ] ``%`` of the image | Not for font sizes.

   .. multichoice::

      :li:`5.4` How do you select the element ``<p class="fact-box">`` in CSS?

      [x] ``.fact-box`` | Yes. A class starts with a dot.
      [ ] ``#fact-box`` | A hash selects an id.
      [ ] ``fact-box`` | Without a dot it looks for a <fact-box> element.
      [ ] ``p:fact-box`` | Not valid.

   .. multichoice::

      :li:`5.4` One rule says ``p { color: black; }`` and another says ``#intro { color: red; }``. What colour is ``<p id="intro">``?

      [x] Red, because an id is more specific than an element | Yes. That is the cascade.
      [ ] Black, because p comes first | Specificity wins before order.
      [ ] Both colours mixed | CSS picks one rule.
      [ ] No colour | One rule wins.

Lesson 6: The box model
~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_06_box_model`

:li:`6.1` Put the layers of the box model in order, from the inside out.

.. ordering:: text
   :no-indent:

   Content
   Padding
   Border
   Margin

:li:`6.4` Is each element **block** or **inline**?

.. classifying::
   :delimiter: =>
   :bins: Block, Inline

   <h1> => Block
   <p> => Block
   <div> => Block
   <section> => Block
   <a> => Inline
   <strong> => Inline
   <span> => Inline
   <img> => Inline

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`6.2` You want more space **inside** a card, between its text and its border. Which property?

      [x] ``padding`` | Yes. Padding is inside the border.
      [ ] ``margin`` | Margin is outside the border.
      [ ] ``border`` | Border is the line itself.
      [ ] ``gap`` | gap spaces items in flexbox or grid.

   .. multichoice::

      :li:`6.2` What does ``margin: 10px 20px;`` mean?

      [x] 10px top and bottom, 20px left and right | Yes.
      [ ] 10px left and right, 20px top and bottom | It is the other way around.
      [ ] 10px top, 20px bottom | Two values mean top/bottom then left/right.
      [ ] 30px on every side | The values are not added.

   .. multichoice::

      :li:`6.3` Which CSS centres a container that has ``max-width: 900px``?

      [x] ``margin: 0 auto;`` | Yes. Auto left and right margins centre it.
      [ ] ``text-align: center;`` | That centres text inside, not the box.
      [ ] ``padding: auto;`` | Padding cannot be auto.
      [ ] ``align: middle;`` | Not a CSS property.

Lesson 7: Semantic HTML and flexbox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_07_layout_flexbox`

:li:`7.1` Match each part of a page to its semantic element.

.. classifying::
   :delimiter: =>
   :bins: <header>, <nav>, <main>, <article>, <aside>, <footer>

   The logo and site name at the top => <header>
   The main menu of links => <nav>
   The main content of this page (only one per page) => <main>
   A blog post that makes sense on its own => <article>
   Related links at the side => <aside>
   Copyright and contact links at the bottom => <footer>

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`7.1` Why use ``<nav>`` instead of ``<div>`` for the menu?

      [x] It tells browsers, search engines and screen readers what that part is for | Yes. Semantic means having meaning.
      [ ] It makes the menu blue | Styling comes from CSS.
      [ ] div is not allowed in HTML | div is allowed, but it has no meaning.
      [ ] It loads faster | It is about meaning.

   .. multichoice::

      :li:`7.2` Which CSS puts the items inside ``.card-row`` side by side?

      [x] ``.card-row { display: flex; }`` | Yes.
      [ ] ``.card-row { float: row; }`` | Not valid.
      [ ] ``.card-row { display: block; }`` | Block stacks them.
      [ ] ``.card-row { flex-direction: column; }`` | That stacks them, and needs display: flex first.

   .. multichoice::

      :li:`7.3` In a header with ``display: flex``, which property puts the logo on the left and the menu on the right?

      [x] ``justify-content: space-between;`` | Yes.
      [ ] ``align-items: center;`` | That lines them up vertically.
      [ ] ``flex-wrap: wrap;`` | That lets items move to a new line.
      [ ] ``gap: 20px;`` | That adds space, but does not push them to the edges.

   .. multichoice::

      :li:`7.3` What does ``flex-wrap: wrap;`` do to a row of cards?

      [x] Lets cards move onto a new line when there is not enough room | Yes.
      [ ] Puts a border around each card | That is border.
      [ ] Squashes every card onto one line | That is what happens without wrap.
      [ ] Hides cards that do not fit | Nothing is hidden.

Lesson 8: Responsive design and accessibility
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_08_responsive_accessibility`

:li:`8.4` Does each one **help** or **harm** accessibility?

.. classifying::
   :delimiter: =>
   :bins: Helps, Harms

   Alt text that describes each meaningful image => Helps
   Every form input has a label => Helps
   Headings in order: h1, then h2, then h3 => Helps
   Captions on videos => Helps
   Link text that says "click here" => Harms
   Light grey text on a white background => Harms
   "Required fields are in red" with no other sign => Harms
   A video that plays with sound as soon as the page opens => Harms

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`8.1` Why must a website work well on phones?

      [x] Many people visit websites on phones, so a site that only works on big screens loses them | Yes.
      [ ] Phones cannot show HTML | They can.
      [ ] Teachers only check on phones | It is about real users.
      [ ] It makes the CSS shorter | Responsive CSS is often longer.

   .. multichoice::

      :li:`8.2` Which rule only applies when the screen is 600px wide or less?

      [x] ``@media (max-width: 600px) { ... }`` | Yes.
      [ ] ``@media (min-width: 600px) { ... }`` | That applies at 600px and wider.
      [ ] ``.phone { width: 600px; }`` | That just sets a width.
      [ ] ``@screen 600px { ... }`` | Not valid CSS.

   .. multichoice::

      :li:`8.2` Without ``<meta name="viewport" content="width=device-width, initial-scale=1.0">``, what happens on a phone?

      [x] The phone pretends to be a big screen and shrinks the whole page | Yes.
      [ ] Nothing changes | The page looks tiny.
      [ ] The page will not load | It loads, but tiny.
      [ ] Images disappear | They shrink with everything else.

   .. multichoice::

      :li:`8.3` Which CSS stops images being wider than the box they are in?

      [x] ``img { max-width: 100%; height: auto; }`` | Yes.
      [ ] ``img { width: 1000px; }`` | That makes them wider.
      [ ] ``img { display: none; }`` | That hides them.
      [ ] ``img { overflow: wrap; }`` | Not a fix for images.

   .. multichoice::

      :li:`8.4` What contrast ratio does normal body text need?

      [x] At least 4.5 : 1 | Yes.
      [ ] At least 1 : 1 | That means no contrast at all.
      [ ] At least 2 : 1 | Too low for normal text.
      [ ] Exactly 21 : 1 | 21 : 1 is the maximum (black on white), not the minimum.

Lesson 9: UX and UI design
~~~~~~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_09_ux_design`

:li:`9.1` Is each one mainly about **UX** (easy to use) or **UI** (how it looks)?

.. classifying::
   :delimiter: =>
   :bins: UX, UI

   Any page can be reached in 2 clicks or fewer => UX
   The menu is in the same place on every page => UX
   The current page is highlighted in the menu => UX
   The buttons have rounded corners => UI
   The site uses a teal and white colour scheme => UI
   The headings use a bold sans serif font => UI

:li:`9.2` Is each design criterion **testable** or **too vague**?

.. classifying::
   :delimiter: =>
   :bins: Testable, Too vague

   All pages display without sideways scrolling at 375 px wide => Testable
   All images have alt text and all text passes a 4.5 : 1 contrast check => Testable
   The site uses no more than 3 colours and 2 fonts => Testable
   The site looks good => Too vague
   It is easy to use => Too vague
   People will like it => Too vague

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`9.3` What does a **site map** show?

      [x] Every page of the site and how the pages link together | Yes.
      [ ] Where the web server is | Not that kind of map.
      [ ] The colours and fonts | That is a style guide.
      [ ] The layout of one page | That is a wireframe.

   .. multichoice::

      :li:`9.3` In a wireframe, what does a box with a cross through it mean?

      [x] An image | Yes.
      [ ] A mistake to delete | It is a standard symbol for an image.
      [ ] A button | Buttons are usually drawn as labelled boxes.
      [ ] A paragraph | Paragraphs are drawn as lines.

   .. multichoice::

      :li:`9.4` You have drawn three home page ideas. What is the best way to choose one?

      [x] Score each idea against your design criteria, then choose the one that meets them best | Yes.
      [ ] Choose the first one you drew | Do not stop at your first idea.
      [ ] Choose the one with the most colours | That is not a criterion.
      [ ] Ask which one is quickest to build | Ease matters, but the criteria come first.

Lesson 10: JavaScript
~~~~~~~~~~~~~~~~~~~~~

Revise: :doc:`web_10_javascript`

:li:`10.2` :li:`10.3` Put the lines in order to make a working dark mode button.

.. ordering:: javascript

   const button = document.querySelector("#theme-button");
   function toggleTheme() {
     document.body.classList.toggle("dark");
   }
   button.addEventListener("click", toggleTheme);

:li:`10.2` :li:`10.3` Sort each part of the code into what it is.

.. classifying::
   :delimiter: =>
   :bins: Variable, Function, Event, Property, Method

   const themeButton = document.querySelector("#theme-button"); => Variable
   let score = 0; => Variable
   function toggleTheme() { ... } => Function
   "click" => Event
   "keydown" => Event
   heading.textContent => Property
   image.src => Property
   classList.toggle("dark") => Method
   addEventListener(...) => Method

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      :li:`10.1` Where should ``<script src="script.js"></script>`` go?

      [x] At the end of the ``<body>`` | Yes. The page loads first, so the elements exist.
      [ ] Before ``<!DOCTYPE html>`` | Nothing goes before the doctype.
      [ ] Inside ``<title>`` | No.
      [ ] Inside ``style.css`` | It goes in the HTML.

   .. multichoice::

      :li:`10.4` In the gallery, what does ``bigImage.src = clicked.src;`` do?

      [x] Copies the clicked thumbnail's picture into the big image | Yes.
      [ ] Deletes the big image | It changes its picture.
      [ ] Adds a yellow border | That is the selected class.
      [ ] Makes the thumbnail bigger | It changes the big image, not the thumbnail.

   .. multichoice::

      :li:`10.4` Why does the dark mode button toggle a CSS class instead of setting colours in JavaScript?

      [x] CSS does the styling and JavaScript only switches the class, so each language does its own job | Yes.
      [ ] JavaScript cannot change colours | It can, but this way is cleaner.
      [ ] Classes load faster than JavaScript | It is about keeping jobs separate.
      [ ] Browsers need a class to show colour | They do not.

   .. multichoice::

      :li:`10.5` The console says ``themebutton is not defined``, but your variable is called ``themeButton``. What is wrong?

      [x] JavaScript is case sensitive: the capital B is missing | Yes.
      [ ] The CSS file is missing | This is a JavaScript name error.
      [ ] The button has no text | The name is spelled differently.
      [ ] JavaScript is turned off | Then there would be no error message.

   .. multichoice::

      :li:`10.5` How do you open the console to look for JavaScript errors?

      [x] Press F12 and click the Console tab | Yes.
      [ ] Press Ctrl + S | That saves your file.
      [ ] Right-click and choose View page source | That only shows the HTML.
      [ ] Open style.css | The console is in the browser.

Debugging challenge
~~~~~~~~~~~~~~~~~~~

:li:`2.4` :li:`5.2` :li:`8.3` :li:`10.5` This page has **one bug in each
language**. Use the ticks, the preview and the **Console** to find and fix all
three.

.. codeplayground:: Fix the portfolio page
   :id: web-revision-debug
   :editor-height: 240
   :height: 300

   --- html ---
   <h1>Sam's Portfolio</h1>
   <img src="images/work3.svg" alt="Skate park banner">
   <p id="message">Click the button to say hello.<p>
   <button id="hello-button">Say hello</button>

   --- css ---
   body { font-family: Arial, sans-serif; }

   img {
     max-width: 100%
     height: auto;
   }

   --- js ---
   const button = document.querySelector("#hello-button");
   const message = document.querySelector("#message");

   function sayHello() {
     message.textContent = "Hello! Thanks for visiting.";
     console.log("Hello shown");
   }

   button.addEventListener("click", sayhello);

   --- checks ---
   none: p + p | HTML bug fixed: the paragraph is closed with </p>, so the browser does not start a second one
   css: max-width\s*:\s*100%\s*; | CSS bug fixed: the max-width line ends with a semicolon
   js: addEventListener\(\s*["']click["']\s*,\s*sayHello\s*\) | JavaScript bug fixed: the function name matches exactly
   console: Hello shown | The button works: you clicked it and the console says "Hello shown"
   noerrors: yes | No errors in the console

   --- solution-html ---
   <h1>Sam's Portfolio</h1>
   <img src="images/work3.svg" alt="Skate park banner">
   <p id="message">Click the button to say hello.</p>
   <button id="hello-button">Say hello</button>

   --- solution-css ---
   body { font-family: Arial, sans-serif; }

   img {
     max-width: 100%;
     height: auto;
   }

   --- solution-js ---
   const button = document.querySelector("#hello-button");
   const message = document.querySelector("#message");

   function sayHello() {
     message.textContent = "Hello! Thanks for visiting.";
     console.log("Hello shown");
   }

   button.addEventListener("click", sayHello);

Exam-style questions
--------------------

These questions are like the written parts of your assessment. Type your answer,
then open the model answer and mark yourself honestly using the marking guidance.

.. structuredquestion:: How a website works
   :total-marks: 6
   :category: Web design

   .. stimulus::

      :li:`1.1, 1.2, 1.3`

      A Year 7 student asks you: "When I type a web address, how does the page
      get onto my screen, and why do websites need three different languages?"

   .. subquestion:: Explain what happens between typing a web address and seeing the page.
      :marks: 3

      .. model-answer::

         A DNS server turns the domain name into an IP address. The browser sends
         a request to the web server at that address. The server sends back the
         HTML, CSS, JavaScript and image files, and the browser reads them and
         draws the page.

      .. marking-guidance::

         1 mark each for: DNS finding the IP address; the request and response
         between browser and server; the browser drawing the page from the files.

   .. subquestion:: Describe the job of HTML, CSS and JavaScript, and explain one reason they are kept separate.
      :marks: 3

      .. model-answer::

         HTML is the content and structure, CSS is the presentation (colours,
         fonts, layout) and JavaScript is the behaviour (what happens on a click).
         Keeping them separate means the look of the whole site can be changed by
         editing one CSS file.

      .. marking-guidance::

         1 mark for all three jobs correct; 1 mark for a reason; 1 mark for
         explaining the benefit.

.. structuredquestion:: Planning a website
   :total-marks: 6
   :category: Web design

   .. stimulus::

      :li:`9.1, 9.2, 9.4`

      A local animal shelter wants a website where families can see dogs that
      need a home and book a visit. Most visitors will use phones.

   .. subquestion:: Explain the difference between UX and UI, using the shelter website as an example.
      :marks: 2

      .. model-answer::

         UX is how easy the site is to use, for example being able to book a
         visit in two clicks. UI is how it looks, for example warm colours and
         large photos of the dogs.

      .. marking-guidance::

         1 mark for UX with an example; 1 mark for UI with an example.

   .. subquestion:: Write two specific, testable design criteria for the website.
      :marks: 2

      .. model-answer::

         Any two specific, testable criteria, such as: "A visitor can reach the
         booking form from the home page in 2 clicks or fewer"; "Every page
         displays without sideways scrolling at 375 px wide"; "Every dog photo
         has alt text".

      .. marking-guidance::

         1 mark for each criterion that could be clearly tested.

   .. subquestion:: Two home page ideas are proposed. Idea A has one big photo and a "Book a visit" button. Idea B has twelve small photos and the button at the bottom. Which better suits the audience, and why?
      :marks: 2

      .. model-answer::

         Idea A, because most visitors use phones: the big photo is easy to see,
         and the button is visible without scrolling, so booking takes fewer
         clicks.

      .. marking-guidance::

         1 mark for a clear choice; 1 mark for a reason linked to phone users or
         the criteria.

.. structuredquestion:: Responsive and accessible
   :total-marks: 6
   :category: Web design

   .. stimulus::

      :li:`8.2, 8.3, 8.4`

      When a student tests their portfolio on a phone (375 px wide), the photos
      spill off the side of the screen and the three cards are squashed into one
      thin row. A classmate who uses a screen reader says the photos are read out
      as "IMG_4021.jpg".

   .. subquestion:: Write the CSS to stop the photos spilling off the screen.
      :marks: 1

      .. model-answer::

         ``img { max-width: 100%; height: auto; }``

   .. subquestion:: Write a media query that stacks the cards in a column on screens 600 px wide or less.
      :marks: 2

      .. model-answer::

         .. code-block:: css

            @media (max-width: 600px) {
              .card-row {
                flex-direction: column;
              }
            }

      .. marking-guidance::

         1 mark for a correct media query; 1 mark for a rule that stacks the
         cards (flex-direction: column, or full-width cards).

   .. subquestion:: Explain the accessibility problem the classmate found and how to fix it.
      :marks: 2

      .. model-answer::

         The images have no useful alt text, so a screen reader reads the file
         name instead. Add alt text that describes each image, such as
         alt="Bouncing ball GIF in a red and yellow style".

      .. marking-guidance::

         1 mark for identifying missing or poor alt text; 1 mark for the fix.

   .. subquestion:: Name one other accessibility check the student should do.
      :marks: 1

      .. model-answer::

         Any one of: check colour contrast is at least 4.5 : 1; tab through the
         page with the keyboard; check headings are in order; add captions to
         video; make sure link text is meaningful.

Crossword
---------

.. crossword:: Web design crossword
   :wordbank:

   BROWSER    | App that shows web pages
   SERVER     | Computer that sends web pages when asked
   ELEMENT    | Opening tag, content and closing tag together
   ATTRIBUTE  | Extra information inside an opening tag
   SELECTOR   | Chooses which elements a CSS rule styles
   PADDING    | Space inside the border of a box
   MARGIN     | Space outside the border of a box
   FLEXBOX    | CSS tool for rows and columns
   WIREFRAME  | Simple box sketch of a page layout
   RESPONSIVE | Fits any screen size
   EVENT      | Something that happens, like a click
   CLASS      | CSS name selected with a dot

Word search
-----------

.. wordsearch:: Web design word search
   :directions: medium
   :answers: button

   HTML
   CSS
   JAVASCRIPT
   BROWSER
   SERVER
   HEADING
   PARAGRAPH
   LINK
   IMAGE
   SELECTOR
   PADDING
   MARGIN
   FLEXBOX
   NAVIGATION
   WIREFRAME
