-- select *  from currency_data;
SELECT 
  MIN("INR") AS min_rate,
  MAX("INR") AS max_rate,
  AVG("INR") AS avg_rate
FROM currency_data;

-- select inr from currency_data;

SELECT 
  "date" AS month,
  AVG("INR") AS avg_inr,
  AVG("GBP") AS avg_gbp,
  AVG("JPY") AS avg_jpy,
  AVG("AUD") AS avg_aud
FROM currency_data
GROUP BY month
ORDER BY month;

-- standar deviation
SELECT
  STDDEV("USD") AS stddev_usd
FROM currency_data;

-- count per currency
SELECT "AUD", COUNT(*) AS count_days
FROM currency_data
GROUP BY "AUD"
ORDER BY count_days DESC;

-- particular date
SELECT *
FROM currency_data
WHERE "date"='2025-07-07'
LIMIT 1;

-- Top 5
SELECT "date", "INR"
FROM currency_data
ORDER BY "INR" DESC
LIMIT 5;

SELECT "date", "INR", "USD"
FROM currency_data
ORDER BY "INR" DESC
LIMIT 5;

-- INR spike
SELECT "date", "INR"
FROM currency_data
WHERE "INR" > (
  SELECT AVG("INR") + 2 * STDDEV("INR")
  FROM currency_data
)
ORDER BY "INR" DESC;



