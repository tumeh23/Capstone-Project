<h1 align="center">ASSWAD – Django E-Commerce Web App</h1>

<p align="center">
  The project demonstrates a full-stack implementation using Django, HTML, and CSS.
</p>

<h2>Project Overview</h2>
<p>
ASSWAD is a Django-based e-commerce web application built as part of the Capstone Project requirement.
It provides a complete online shopping experience with product browsing, cart management, and order handling.
</p>

<h2>Features</h2>
<ul>
  <li>User registration, login, and logout</li>
  <li>Product listing and detail view</li>
  <li>Add to cart, update quantity, and checkout</li>
  <li>Order creation and tracking</li>
  <li>Admin product management</li>
</ul>

<h2>Tech Stack</h2>
<ul>
  <li><b>Backend:</b> Django 5</li>
  <li><b>Frontend:</b> HTML, CSS</li>
  <li><b>Database:</b> SQLite</li>
  <li><b>Language:</b> Python 3.13</li>
</ul>

<h2>Data Models</h2>
<p>Models:</p>
<ul>
  <li><b>Product:</b> item info</li>
  <li><b>Cart:</b> items added by user or session</li>
  <li><b>UserInfo:</b> user shipping details</li>
  <li><b>Order:</b> stores user’s order</li>
  <li><b>OrderItem:</b> link between orders and products</li>
</ul>
<p>Relationships::</p>
<ul>
  <li>One-to-Many → User ↔ UserInfo</li>
  <li>One-to-Many → User → Cart, Order</li>
  <li>Many-to-Many → Order ↔ Product (through OrderItem)</li>
</ul>

<h2>User Stories</h2>
<ul>
  <li>As a visitor, I can view all available products.</li>
  <li>As a user, I can register, log in, and manage my cart.</li>
  <li>As a user, I can add products to the cart and complete checkout.</li>
  <li>As an admin, I can add, edit, or delete products.</li>
</ul>

<h2>Future Improvements</h2>
<ul>
  <li>Product search and filtering</li>
  <li>Order tracking page</li>
  <li>Payment gateway integration</li>
  <li>Product review system</li>
</ul>

<h2>Contributors</h2>
<ul>
  <li><b>Ahmad Khalid Tumeh</b> – UI/UX & Frontend & Backend & database design</li>
</ul>

