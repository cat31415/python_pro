const statusMessage = document.querySelector("#status");
const userList = document.querySelector("#users");
const limit = document.querySelector("#limit")
const sel = document.querySelector("#sel")

async function loadUsers() {
  sel.disabled = true;
  statusMessage.textContent = "Загружаем пользователей…";
  userList.replaceChildren();

  try {
    
    if (!Number.isInteger(limit.valueAsNumber) || limit.valueAsNumber < 1) {
        throw new Error("Введите целое положительное число.");
      }

    const response = await fetch(`https://jsonplaceholder.typicode.com/posts?userId=${limit.value}`);

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const users = await response.json();

    for (const user of users) {
      const item = document.createElement("li");
      item.textContent = user.title
      userList.append(item);
    }

    statusMessage.textContent = `Посты в списке — ${users.length}.`;
  } catch (error) {
    statusMessage.textContent = `Не удалось загрузить Посты . ${error.message}`;
  } finally {
    sel.disabled = false;
  }
}

sel.addEventListener("click", loadUsers);