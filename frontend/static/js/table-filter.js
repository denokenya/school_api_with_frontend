document.addEventListener('DOMContentLoaded', function() {
    // Find all filter inputs
    const filterInputs = document.querySelectorAll('.table-filter-input');
    
    filterInputs.forEach(input => {
        const tableId = input.dataset.tableId;
        const table = document.getElementById(tableId);
        
        if (!table) return;
        
        input.addEventListener('input', function() {
            const query = this.value.toLowerCase().trim();
            const rows = table.querySelectorAll('tbody tr');
            let visibleCount = 0;
            
            rows.forEach(row => {
                const text = row.textContent.toLowerCase();
                
                if (text.includes(query)) {
                    row.style.display = '';
                    visibleCount++;
                } else {
                    row.style.display = 'none';
                }
            });
            
            // Show "no data" message if all rows are hidden
            let noDataRow = table.querySelector('tr.no-results-row');
            if (!noDataRow && visibleCount === 0 && rows.length > 0) {
                noDataRow = document.createElement('tr');
                noDataRow.className = 'no-results-row';
                noDataRow.innerHTML = `<td colspan="100%" style="text-align: center; padding: 2rem; color: #7f8c8d;">No results match "${query}"</td>`;
                table.querySelector('tbody').appendChild(noDataRow);
            } else if (noDataRow && visibleCount > 0) {
                noDataRow.remove();
            }
        });
    });
});
