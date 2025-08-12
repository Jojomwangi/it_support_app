async function loadUsers() {
  const res = await fetch('/api/users');
  const users = await res.json();
  const tbody = document.querySelector('#usersTable tbody');
  tbody.innerHTML = '';

  users.forEach(user => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${user.id}</td>
      <td>${user.name}</td>
      <td>${user.email}</td>
      <td>${user.role}</td>
      <td>
        <select data-id="${user.id}" class="role-select">
          <option value="employee" ${user.role === 'employee' ? 'selected' : ''}>Employee</option>
          <option value="itstaff" ${user.role === 'itstaff' ? 'selected' : ''}>IT Staff</option>
          <option value="admin" ${user.role === 'admin' ? 'selected' : ''}>Admin</option>
        </select>
      </td>
      <td>
        <button data-id="${user.id}" class="delete-btn">Delete</button>
      </td>
    `;
    tbody.appendChild(row);
  });

  document.querySelectorAll('.role-select').forEach(select => {
    select.addEventListener('change', async (e) => {
      const userId = e.target.dataset.id;
      const newRole = e.target.value;
      await fetch(`/api/users/${userId}/role`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role: newRole }),
      });
      alert(`Role updated to ${newRole}`);
      loadUsers();
    });
  });

  document.querySelectorAll('.delete-btn').forEach(btn => {
    btn.addEventListener('click', async (e) => {
      const userId = e.target.dataset.id;
      if (confirm("Are you sure you want to delete this user?")) {
        await fetch(`/api/users/${userId}`, { method: 'DELETE' });
        alert("User deleted");
        loadUsers();
      }
    });
  });
}

async function loadIssues() {
  const res = await fetch('/api/issues');
  const issues = await res.json();
  const tbody = document.querySelector('#issuesTable tbody');
  tbody.innerHTML = '';
  issues.forEach(issue => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${issue.id}</td>
      <td>${issue.title}</td>
      <td>${issue.description}</td>
      <td>${issue.urgency}</td>
      <td>${issue.status}</td>
    `;
    tbody.appendChild(row);
  });
}

document.addEventListener('DOMContentLoaded', () => {
  loadUsers();
  loadIssues();
});
