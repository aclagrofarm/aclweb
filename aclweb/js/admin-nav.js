// Shared admin sidebar. Every admin page except dashboard.html gets the same menu,
// so links never go missing between pages. Load this BEFORE admin-permissions.js,
// which hides the links a staff member may not open.
(() => {
  const nav = document.querySelector('.admin-sidebar nav');
  if (!nav) return;

  const groups = [
    ['User Management', [
      ['user-management.html#customers', 'Users and Customers', 'customers'],
      ['agent-applications.html', 'Agent Applications', 'agent_applications']
    ]],
    ['Role &amp; Permission', [
      ['dashboard.html?panel=account', 'Admins, Operators and Permissions', 'account_management']
    ]],
    ['Branch Management', [
      ['branches.html', 'Manage Branches', 'branches']
    ]],
    ['Project Management', [
      ['projects.html', 'Agriculture Projects', 'projects'],
      ['customer-projects.html', 'Project Approvals', 'project_approvals'],
      ['customer-projects.html?view=completed', 'Completed Projects', 'my_projects']
    ]],
    ['Investment Management', [
      ['investment-applications.html', 'Investment Applications', 'investment_applications']
    ]],
    ['Services Management', [
      ['services.html', 'Manage Services', 'services']
    ]],
    ['Blog &amp; SEO Management', [
      ['blog.html', 'Manage Blog and SEO', 'blog']
    ]],
    ['Gallery Management', [
      ['gallery.html', 'Manage Gallery', 'gallery']
    ]],
    ['Contact &amp; Enquiry', [
      ['inquiries.html', 'Customer Enquiries', 'inquiries']
    ]],
    ['Website &amp; System Settings', [
      ['settings.html', 'Logo, Language and Site Settings', 'settings']
    ]],
    ['Inventory', [
      ['inventory.html', 'Inventory Management', 'inventory']
    ]],
    ['Database &amp; Backup', [
      ['database-backups.html', 'Backup and Restore', null, 'super_admin']
    ], 'super_admin'],
    ['Activity Logs', [
      ['activity-logs.html', 'View Audit History', null, 'super_admin']
    ], 'super_admin']
  ];

  const here = new URL(window.location.href);
  const herePage = here.pathname.split('/').pop() || 'dashboard.html';
  const hereView = here.searchParams.get('view');

  const isCurrent = (href) => {
    const target = new URL(href, window.location.href);
    return target.pathname.split('/').pop() === herePage
      && target.searchParams.get('view') === hereView
      && !target.searchParams.has('panel');
  };

  const linkHtml = ([href, label, permission, role]) => {
    const attrs = [`href="${href}"`];
    if (permission) attrs.push(`data-staff-permission="${permission}"`);
    if (role) attrs.push(`data-required-role="${role}"`);
    if (isCurrent(href)) attrs.push('aria-current="page"');
    return `<a ${attrs.join(' ')}>${label}</a>`;
  };

  nav.innerHTML = [
    '<a href="dashboard.html">Dashboard</a>',
    ...groups.map(([title, links, role]) => {
      const open = links.some(([href]) => isCurrent(href)) ? ' open' : '';
      const roleAttr = role ? ` data-required-role="${role}"` : '';
      return `<details class="admin-nav-group"${roleAttr}${open}><summary>${title}</summary>`
        + `<div class="admin-nav-submenu">${links.map(linkHtml).join('')}</div></details>`;
    })
  ].join('');

  // Role-only groups stay hidden until admin-permissions.js confirms the role.
  for (const group of nav.querySelectorAll('details[data-required-role]')) group.hidden = true;
})();
