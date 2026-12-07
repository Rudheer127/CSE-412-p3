-- Made-up sample data (no real people or tax info)
INSERT INTO app_user (user_id, full_name, email) OVERRIDING SYSTEM VALUE VALUES
    (1, 'Maya Patel',   'maya.patel@example.com'),
    (2, 'Jordan Reyes', 'jordan.reyes@example.com'),
    (3, 'Priya Raman',  'priya.raman@example.com'),
    (4, 'Marcus Bell',  'marcus.bell@example.com'),
    (5, 'Elena Novak',  'elena.novak@example.com'),
    (6, 'Sam Okafor',   'sam.okafor@example.com');

INSERT INTO tax_year (tax_year_id, user_id, tax_year, record_status, result_type, result_amount) OVERRIDING SYSTEM VALUE VALUES
    (1, 1, 2025, 'filed', 'refund', 1240.00),
    (2, 1, 2026, 'in_progress', NULL, NULL),
    (3, 2, 2025, 'filed', 'refund', 386.00),
    (4, 2, 2026, 'in_progress', NULL, NULL),
    (5, 3, 2025, 'filed', 'amount_owed', 912.00),
    (6, 3, 2026, 'in_progress', NULL, NULL),
    (7, 4, 2025, 'ready_to_file', NULL, NULL),
    (8, 4, 2026, 'in_progress', NULL, NULL),
    (9, 5, 2025, 'filed', 'refund', 210.00),
    (10, 5, 2026, 'in_progress', NULL, NULL),
    (11, 6, 2026, 'in_progress', NULL, NULL);

-- Income: quarterly (2025) / monthly (2026) paychecks plus a few side jobs
INSERT INTO income_record (tax_year_id, income_source, amount, record_date, note) VALUES
    (1, 'Brightline Software - wages', 20700.00, '2025-03-31', 'Q1 paystubs total'),
    (1, 'Brightline Software - wages', 20700.00, '2025-06-30', 'Q2 paystubs total'),
    (1, 'Brightline Software - wages', 20700.00, '2025-09-30', 'Q3 paystubs total'),
    (1, 'Brightline Software - wages', 20700.00, '2025-12-31', 'Q4 paystubs total'),
    (1, 'Freelance design - Copper Cafe', 1800.00, '2025-05-14', 'logo + menu'),
    (1, 'Freelance design - Desert Bloom Florist', 950.00, '2025-10-02', NULL),
    (3, 'University - TA stipend', 4200.00, '2025-05-15', 'Spring semester'),
    (3, 'University - TA stipend', 4200.00, '2025-12-15', 'Fall semester'),
    (5, 'Salon wages', 38000.00, '2025-12-31', 'Annual'),
    (5, 'Saguaro Labs - wages', 12000.00, '2025-12-31', NULL),
    (7, 'Valley Medical Center - wages', 52000.00, '2025-12-31', 'Annual'),
    (7, 'Condo rental income', 14400.00, '2025-12-31', '12 x 1200'),
    (9, 'Pension distribution', 18600.00, '2025-12-31', NULL),
    (9, 'Brokerage dividends', 3400.00, '2025-12-31', NULL);
INSERT INTO income_record (tax_year_id, income_source, amount, record_date, note)
SELECT ty, src, amt, (DATE '2026-01-28' + (m || ' month')::interval)::date, 'monthly paycheck (gross)'
FROM (VALUES (2,'Brightline Software - wages',7250.00),
             (4,'University - TA stipend',2200.00),
             (6,'Freelance photography',1650.00),
             (8,'Valley Medical Center - wages',4300.00),
             (10,'Pension distribution',1550.00)) v(ty, src, amt),
     generate_series(0, 8) m;
INSERT INTO income_record (tax_year_id, income_source, amount, record_date, note) VALUES
    (8, 'Condo rental income', 1200.00, '2026-06-01', NULL),
    (10, 'Brokerage dividends', 410.00, '2026-06-30', 'Q2');

INSERT INTO expense_record (tax_year_id, category, amount, record_date, note) VALUES
    (1, 'Software', 240.00, '2025-02-10', 'design tools'),
    (1, 'Charity', 150.00, '2025-12-15', 'food bank'),
    (2, 'Equipment', 629.99, '2026-02-18', 'tablet'),
    (3, 'Tuition', 8400.00, '2025-08-20', NULL),
    (4, 'Tuition', 4400.00, '2026-01-15', NULL),
    (4, 'Books', 536.80, '2026-01-20', NULL),
    (4, 'Student loan interest', 4000.00, '2026-06-30', NULL),
    (5, 'Equipment', 1900.00, '2025-02-01', 'camera body'),
    (6, 'Equipment', 749.00, '2026-03-12', '50mm lens'),
    (6, 'Equipment', 749.00, '2026-03-12', '50mm lens'),
    (6, 'Travel', 706.25, '2026-05-02', 'client shoot'),
    (7, 'Mortgage interest', 6200.00, '2025-12-31', NULL),
    (7, 'Property tax', 1850.00, '2025-10-05', NULL),
    (8, 'Mortgage interest', 2320.00, '2026-06-30', NULL),
    (9, 'Medical', 2100.00, '2025-07-18', NULL),
    (10, 'Medical', 875.00, '2026-04-01', NULL);

INSERT INTO tax_payment (tax_year_id, payment_type, amount, payment_date) VALUES
    (1, 'withholding', 11300.00, '2025-12-31'), (2, 'withholding', 9450.00, '2026-10-28'),
    (3, 'withholding', 1420.00, '2025-12-31'), (4, 'withholding', 1180.00, '2026-10-25'),
    (5, 'estimated', 650.00, '2025-04-15'), (5, 'estimated', 650.00, '2025-06-16'),
    (5, 'estimated', 650.00, '2025-09-15'), (5, 'balance_due', 912.00, '2026-04-15'),
    (6, 'estimated', 800.00, '2026-04-15'), (6, 'estimated', 800.00, '2026-06-15'),
    (6, 'estimated', 800.00, '2026-09-15'), (7, 'withholding', 8900.00, '2025-12-31'),
    (7, 'extension', 1500.00, '2026-04-15'), (8, 'withholding', 7600.00, '2026-10-31'),
    (9, 'estimated', 1100.00, '2025-04-15'), (9, 'estimated', 1100.00, '2025-09-15'),
    (10, 'estimated', 1150.00, '2026-04-15');

INSERT INTO tax_document (tax_year_id, document_type, document_name, received_status, date_received) VALUES
    (1, 'W-2', 'W-2 from Brightline Software', 'received', '2026-01-24'),
    (1, '1099-NEC', '1099-NEC from Copper Cafe', 'received', '2026-02-02'),
    (1, 'receipt', 'Food bank donation receipt', 'received', '2025-12-15'),
    (2, 'W-2', 'W-2 from Brightline Software', 'pending', NULL),
    (2, '1099-NEC', '1099-NEC from Sunset Yoga Studio', 'pending', NULL),
    (2, '1099-INT', '1099-INT from Online Savings', 'pending', NULL),
    (2, 'receipt', 'Charity receipt - March', 'received', '2026-03-03'),
    (3, 'W-2', 'W-2 from university', 'received', '2026-01-30'),
    (3, 'W-2', 'W-2 from Saguaro Labs', 'received', '2026-01-28'),
    (3, '1098-T', '1098-T tuition statement', 'received', '2026-01-31'),
    (3, '1098-E', '1098-E student loan interest', 'received', '2026-01-29'),
    (4, 'W-2', 'W-2 from university', 'pending', NULL),
    (4, '1098-T', '1098-T tuition statement', 'pending', NULL),
    (5, '1099-NEC', '1099-NEC from Kestrel Bank', 'received', '2026-01-31'),
    (5, '1099-K', '1099-K from online shop', 'received', '2026-02-10'),
    (5, 'receipt', 'Camera body receipt', 'received', '2025-02-01'),
    (6, '1099-K', '1099-K from online shop', 'pending', NULL),
    (6, '1099-NEC', '1099-NEC from Mesa Candle Co', 'pending', NULL),
    (6, 'receipt', '50mm lens receipt', 'received', '2026-03-12'),
    (7, 'W-2', 'W-2 from Valley Medical Center', 'received', '2026-01-27'),
    (7, '1098', '1098 mortgage interest statement', 'received', '2026-01-25'),
    (7, 'receipt', 'AC repair invoice', 'received', '2025-07-18'),
    (7, 'other', 'County property tax bill', 'received', '2025-10-05'),
    (8, 'W-2', 'W-2 from Valley Medical Center', 'pending', NULL),
    (8, '1098', '1098 mortgage interest statement', 'pending', NULL),
    (9, '1099-DIV', '1099-DIV from brokerage', 'received', '2026-02-14'),
    (9, '1099-INT', '1099-INT from credit union', 'received', '2026-01-31'),
    (9, 'other', '1099-R pension statement', 'received', '2026-01-26'),
    (10, '1099-DIV', '1099-DIV from brokerage', 'pending', NULL),
    (10, 'other', '1099-R pension statement', 'pending', NULL);

SELECT setval(pg_get_serial_sequence('app_user','user_id'), (SELECT MAX(user_id) FROM app_user));
SELECT setval(pg_get_serial_sequence('tax_year','tax_year_id'), (SELECT MAX(tax_year_id) FROM tax_year));
