// Adiciona produto ao carrinho
function addToCart(id, nome, preco) {
  let cart = getCart();

  const existing = cart.find((item) => item.id === id);

  if (existing) {
    existing.qtd += 1;
  } else {
    cart.push({
      id: id,
      nome: nome,
      preco: preco,
      qtd: 1,
    });
  }

  saveCart(cart);
  updateCartCount();
  alert("Produto adicionado ao carrinho!");
}

saveCart(cart);
updateCartCount();
alert("Produto adicionado ao carrinho!");
    