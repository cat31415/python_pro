
const loadButton = document.querySelector("#load-users");
const statusMessage = document.querySelector("#status");
const userList = document.querySelector("#users");

async function loadUsers() {
  loadButton.disabled = true;
  statusMessage.textContent = "Загружаем пользователей…";
  userList.replaceChildren();

  try {
    const response = await fetch("https://jsonplaceholder.typicode.com/users");

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const users = await response.json();

    for (const user of users) {
      const item = document.createElement("li");
      item.textContent = `${user.name}-${user.address.city}`
      userList.append(item);
    }

    statusMessage.textContent = `Пользователей в списке — ${users.length}.`;
  } catch (error) {
    statusMessage.textContent = `Не удалось загрузить пользователей. ${error.message}`;
  } finally {
    loadButton.disabled = false;
  }
}

// Покажи имя и город. Дополни каждую строку списка городом из user.address.city. Первая строка должна выглядеть так — Leanne Graham — Gwenborough. https://jsonplaceholder.typicode.com/
loadButton.addEventListener("click", loadUsers);