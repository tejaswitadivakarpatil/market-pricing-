-- Portfolio overview
SELECT COUNT(*) AS listings, ROUND(AVG(nightly_price),0) AS avg_nightly_price, COUNT(DISTINCT host_id) AS hosts FROM listings;

-- Average nightly price by city
SELECT city, ROUND(AVG(nightly_price),0) AS avg_price FROM listings GROUP BY city ORDER BY avg_price DESC;

-- Room-type pricing
SELECT room_type, COUNT(*) AS listings, ROUND(AVG(nightly_price),0) AS avg_price FROM listings GROUP BY room_type ORDER BY avg_price DESC;

-- Multi-listing host share
WITH hosts AS (SELECT host_id, COUNT(*) AS n FROM listings GROUP BY host_id) SELECT SUM(CASE WHEN n>1 THEN n ELSE 0 END) AS multi_host_listings, ROUND(100.0*SUM(CASE WHEN n>1 THEN n ELSE 0 END)/SUM(n),1) AS listing_share_pct FROM hosts;
