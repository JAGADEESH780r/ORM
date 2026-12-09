# Django ORM Practical Exercise

## College Canteen – Food Order Tracker

### Problem Statement

Your college canteen wants to develop a Django application to manage food orders. Create a Django model to store order details and use Django ORM to perform database operations.

### Task 1: Create the Model

Create a Django model named `FoodOrder` with the following fields:

| S. No. | Field Name    | Data Type    |
| -----: | ------------- | ------------ |
|      1 | customer_name | CharField    |
|      2 | food_item     | CharField    |
|      3 | quantity      | IntegerField |
|      4 | price         | IntegerField |
|      5 | is_delivered  | BooleanField |

### Task 2: Insert the Following Data

Insert the following five food orders into the database.

| S. No. | Customer Name | Food Item    | Quantity | Price (₹) | Is Delivered |
| -----: | ------------- | ------------ | -------: | --------: | ------------ |
|      1 | Arun          | Pizza        |        2 |       250 | Yes          |
|      2 | Priya         | Burger       |        1 |       120 | No           |
|      3 | Karthik       | Sandwich     |        3 |       180 | Yes          |
|      4 | Divya         | Pizza        |        1 |       125 | No           |
|      5 | Sanjay        | French Fries |        2 |       160 | No           |

**Program**
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">
    <title>Royal Restaurant</title>
    <link rel="stylesheet" href="style.css">
</head>

<body>

    <header>
        <h1>Royal Restaurant</h1>
        <nav>
            <a href="#home">Home</a>
            <a href="#menu">Menu</a>
            <a href="#services">Services</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <section id="home" class="hero">
        <h1>Welcome to Royal Restaurant</h1>
        <p>Delicious Food, Great Taste!</p>
        <a href="#menu" class="btn">View Menu</a>
    </section>

    <section id="menu">
        <h2>Our Menu</h2>

        <div class="menu">

            <div class="card">
                <h1>🍕</h1>
                <h3>Pizza</h3>
                <p>₹199</p>
            </div>

            <div class="card">
                <h1>🍔</h1>
                <h3>Burger</h3>
                <p>₹99</p>
            </div>

            <div class="card">
                <h1>🍛</h1>
                <h3>Biryani</h3>
                <p>₹180</p>
            </div>

        </div>
    </section>

    <section id="services">
        <h2>Our Services</h2>
        <p>Dine In | Takeaway | Home Delivery</p>
    </section>

    <section id="contact">
        <h2>Contact Us</h2>
        <p>Email: contact@example.com</p>
        <p>Location: Chennai</p>
    </section>

    <footer>
        <p>© 2026 Royal Restaurant</p>
    </footer>

</body>
</html>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #fff5e6;
    text-align: center;
}

header {
    background: #8b0000;
    color: white;
    padding: 20px;
}

nav {
    margin-top: 15px;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 10px;
}

.hero {
    background: #ffcc80;
    padding: 70px 20px;
}

.hero p {
    margin: 15px;
}

.btn {
    display: inline-block;
    background: #8b0000;
    color: white;
    padding: 12px 25px;
    border-radius: 5px;
    text-decoration: none;
}

section {
    padding: 35px 20px;
}

.menu {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-top: 25px;
}

.card {
    background: white;
    width: 200px;
    padding: 25px;
    border-radius: 10px;
    box-shadow: 0 4px 8px #cccccc;
}

.card h1 {
    font-size: 50px;
}

.card p {
    margin-top: 10px;
    color: #8b0000;
}

footer {
    background: #222;
    color: white;
    padding: 20px;
}
**Output**
<img width="1001" height="1080" alt="Screenshot 2026-12-09 180104" src="https://github.com/user-attachments/assets/6ed91a7d-2531-4348-bdc4-11cc7a58887c" />

### Name: jagadeesh c
### Reg no: 26019137
### Date: 08/10/2026
