# Experiment 12 Part B: Session & Cookie State Management in Node.js



**Course:** Backend Development  
**(SAP:- 590014609)**


---

## 🎯 Aim & Objectives

### Aim
To understand the stateless nature of HTTP and implement client-side (cookies) and server-side (sessions) state management mechanisms in a Node.js/Express web application for user authentication and session-specific data persistence.

### Key Objectives
1. **Stateless Protocol Awareness**: Comprehend why state management is necessary over HTTP.
2. **Cookie Management**: Set, retrieve, and clear client-side HTTP cookies using `cookie-parser` with `HttpOnly` and `maxAge` security flags.
3. **Session Management**: Implement server-side session tracking using `express-session` with secret keys, session stores, and session expiration.
4. **Authentication & Authorization**: Protect sensitive routes using custom authentication middleware (`authMiddleware`).
5. **Session Data Persistence**: Build session-scoped interactive components (e.g., a per-session To-Do list manager).

---

## 📚 Theoretical Background

### Why HTTP is Stateless
HTTP is a stateless protocol; every request sent from a client to a server is treated independently. Without state management, web servers cannot natively recognize whether sequential requests come from the same user.

### Cookies vs. Sessions

| Feature | Cookie | Session |
|---------|--------|---------|
| **Storage Location** | Client Browser | Server Memory / Database |
| **Data Capacity** | Small (~4KB max) | Large (Server capacity limit) |
| **Security** | Visible to user (unless `HttpOnly`) | Highly Secure (Sensitive data stays on server) |
| **Ideal For** | User preferences, theme, UI state | Authentication, user IDs, shopping carts |

### How Sessions & Cookies Work Together
1. User logs in with credentials.
2. Server validates user and initializes a session object (`req.session.user`).
3. Server generates a unique Session ID and sends it back to the client as an `HttpOnly` cookie (`connect.sid`).
4. Subsequent requests automatically include the `connect.sid` cookie, enabling the server to look up the active session.
5. On logout, the server calls `req.session.destroy()` and clears the cookie via `res.clearCookie()`.

---

## 💻 Practice Tasks

1. **Simple User Login & Session Auth**: Build a registration and login system that stores user sessions upon successful login and redirects unauthorized requests.
2. **Protected Dashboard Route**: Implement middleware that verifies active sessions before allowing access to private routes.
3. **Session-based To-Do List**: Create a To-Do list manager where items are stored per user session (`req.session.todos`).
4. **Cookie Preference Setting**: Store user theme settings in a cookie and apply the preference across requests.

---

## 📌 Conclusion

In this experiment, session and cookie management mechanisms were successfully implemented using Node.js, Express, `express-session`, and `cookie-parser`. The lab demonstrated handling user authentication sessions, implementing route authorization middleware, managing client-side cookies securely, and storing per-session interactive data.


## How to Make (Step by Step)

1. Create the project folder and the files listed in this README.
2. Add the required HTML, CSS, JavaScript, server, database, or data logic.
3. Connect the files and implement the features described above.
4. Test each feature locally and correct any errors.

## Steps to Run

1. Open a terminal in this experiment folder.
2. Install the required dependencies, if any.
3. Start the local server or open the HTML file as described above.
4. Open the displayed local URL in a browser and test the application.

## 💡 Code Snippet

```js
function authMiddleware(req, res, next) {
  if (req.session.user) return next();
  res.redirect('/login');
}

app.get('/dashboard', authMiddleware, (req, res) => {
  res.send(`Welcome, ${req.session.user.username}`);
});
```

<p style="text-align:center; margin-top:32px;"><a href="./README.pdf" download="README.pdf" style="display:inline-block; padding:18px 32px; border:2px solid #9aa7b2; border-radius:10px; background:#ffffff; color:#1f2937; font-size:24px; text-decoration:none;">PDF</a></p>

