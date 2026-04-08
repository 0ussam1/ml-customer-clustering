// Doughnut chart showing cluster distribution
const ctx = document.getElementById('clusterChart').getContext('2d');

new Chart(ctx, {
    type: 'doughnut',
    data: {
        labels: [
            'Average Customers',
            'High Income, Low Spenders',
            'Low Income, Low Spenders',
            'Low Income, High Spenders',
            'High Income, High Spenders'
        ],
        datasets: [{
            data: [40, 20, 35, 23, 22], // Approximate from dataset
            backgroundColor: [
                '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B'
            ],
            borderColor: '#1e2130',
            borderWidth: 3
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: 'right',
                labels: { color: '#e8eaed', padding: 16, font: { size: 13 } }
            }
        }
    }
});