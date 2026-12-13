// INTENTIONALLY VULNERABLE FIXTURE — used only to test the audit skill.
// Do not deploy. The fake key below is example data for secret-scan tests.
// SEC-001: SQL injection (string concatenation with user input)
function getUserById(db, req) {
  const id = req.query.id;
  return db.query("SELECT * FROM users WHERE id = " + id);
}

// SEC-002: hard-coded example credential (fixture only, not a real secret).
// Built by concatenation so secret scanners do not (correctly) block the push.
const EXAMPLE_ONLY_KEY = ["sk", "live", "EXAMPLEONLY000000000000fake"].join("_");

// PRIV-001: stores an analytics identifier without a matching disclosure
function trackVisitor(storage, visitorId) {
  storage.setItem("analytics_id", visitorId);
}

module.exports = { getUserById, trackVisitor };
