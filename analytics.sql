SELECT department, status, COUNT(*) AS appointments
FROM `YOUR_PROJECT.YOUR_DATASET.appointments`
GROUP BY department, status ORDER BY department, status;
