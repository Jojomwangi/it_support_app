async function loadIssues() {
  const res = await fetch('/api/issues');
  if (!res.ok) {
    console.error('Failed to fetch issues');
    return;
  }
  const issues = await res.json();
  const tbody = document.querySelector('#issuesTable tbody');
  tbody.innerHTML = '';
  issues.forEach(issue => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${issue.title}</td>
      <td>${issue.description}</td>
      <td>${issue.floor}</td>
      <td>${issue.department}</td>
      <td>${issue.urgency}</td>
      <td>${issue.status}</td>
    `;
    tbody.appendChild(row);
  });
}

document.addEventListener('DOMContentLoaded', loadIssues);
