// script.js — Updated for homepage to show all products from DB

// Load all products on homepage
window.onload = async () => {
    try {
        const response = await fetch('/all_products'); // fetch all products from backend
        const data = await response.json();
        displayProducts(data);
    } catch (err) {
        console.error(err);
        alert("Failed to load homepage products");
    }
};

// Display product cards (used both for homepage and search)
function displayProducts(data) {
    const container = document.getElementById("resultContainer");
    container.innerHTML = ""; // clear previous content

    // Group products to find min price per product
    const grouped = {};
    data.forEach(item => {
        if (!grouped[item.product]) grouped[item.product] = [];
        grouped[item.product].push(item);
    });

    for (const productName in grouped) {
        const items = grouped[productName];
        const minPrice = Math.min(...items.map(i => parseFloat(i.price)));

        items.forEach(item => {
            const card = document.createElement("div");
            card.className = "product-card";
            if (parseFloat(item.price) === minPrice) card.classList.add("cheapest");

            // Product Name
            const productTitle = document.createElement("h3");
            productTitle.textContent = item.product;
            card.appendChild(productTitle);

            // Store Link
            const storeLink = document.createElement("a");
            storeLink.href = item.store_url;
            storeLink.target = "_blank";
            storeLink.textContent = item.store;
            storeLink.className = "store-link";
            card.appendChild(storeLink);

            // Price Section
            const priceDiv = document.createElement("div");
            priceDiv.className = "price-div";

            const oldPrice = document.createElement("span");
            oldPrice.textContent = "₹" + item.old_price;
            oldPrice.className = "old-price";
            priceDiv.appendChild(oldPrice);

            const newPrice = document.createElement("span");
            newPrice.textContent = "₹" + item.price;
            newPrice.className = "new-price";
            priceDiv.appendChild(newPrice);

            const discount = item.old_price - item.price;
            const discountSpan = document.createElement("span");
            discountSpan.textContent = discount > 0 ? `Save ₹${discount}` : "";
            discountSpan.className = "discount";
            priceDiv.appendChild(discountSpan);

            card.appendChild(priceDiv);
            container.appendChild(card);
        });
    }
}

// Search functionality
async function searchProduct() {
    let product = document.getElementById("productInput").value.trim();
    if (!product) { alert("Please enter a product name"); return; }

    try {
        const response = await fetch(`/price/${product}`);
        const data = await response.json();
        displayProducts(data);
    } catch (err) {
        console.error(err);
        alert("Failed to fetch prices");
    }
}