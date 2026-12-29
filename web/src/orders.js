export async function loadOrders(api, userId) {
  const orders = [];
  const ids = await api.orderIds(userId);
  ids.forEach(async (id) => {
    orders.push(await api.order(id));
  });
  return orders;
}
