// ===== Status do carrinho =====

function getCart() {
  return JSON.parse(localStorage.getItem("cart")) || [];
}

function saveCart(cart) {
  localStorage.setItem("cart", JSON.stringify(cart));
}

// ===== Conta =====

function updateCartCount() {
  const cart = getCart();

  const total = cart.reduce((sum, item) => {
    const qtd = Number(item.qtd) || 0;
    return sum + qtd;
  }, 0);

  const counter = document.getElementById("cart-count");
  if (counter) {
    counter.textContent = total;
  }
}

// ===== renderização de pagina =====

function renderCart() {
  const container = document.getElementById("cart-container");
  const totalDiv = document.getElementById("cart-total");

  if (!container) return;

  const cart = getCart();

  if (cart.length === 0) {
    container.innerHTML = "<p>Carrinho vazio.</p>";
    if (totalDiv) totalDiv.textContent = "";
    return;
  }

  let total = 0;
  container.innerHTML = "";

  cart.forEach((item) => {
    const subtotal = item.preco * item.qtd;
    total += subtotal;

    const div = document.createElement("div");
    div.innerHTML = `
            <p>
                <strong>${item.nome}</strong> —
                ${item.qtd} x R$ ${item.preco.toFixed(2)}
                = R$ ${subtotal.toFixed(2)}
                <button onclick="removeItem(${item.id})">Remover</button>
            </p>
        `;
    container.appendChild(div);
  });

  if (totalDiv) {
    totalDiv.textContent = "Total: R$ " + total.toFixed(2);
  }
}

// ===== acoes carrinho =====

function removeItem(id) {
  let cart = getCart();
  cart = cart.filter((item) => item.id !== id);
  saveCart(cart);
  renderCart();
  updateCartCount();
}

function checkout() {
  if (getCart().length === 0) {
    alert("Carrinho vazio!");
    return;
  }

  alert("Compra finalizada com sucesso! 🎉");
  localStorage.removeItem("cart");
  renderCart();
  updateCartCount();
}
