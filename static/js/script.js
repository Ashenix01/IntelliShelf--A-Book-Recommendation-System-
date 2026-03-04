
// Header disappears after 4 seconds and permanent header appears
setTimeout(() => {
    const tempHeader = document.getElementById('rec-header');
    const permHeader = document.getElementById('perm-header');
    if (tempHeader) {
        tempHeader.style.display = 'none';
    }
    if (permHeader) {
        permHeader.style.display = 'block';
    }
}, 4000);
