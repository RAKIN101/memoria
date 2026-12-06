# Project: MEMORIA — Infinite 3D Personal Memory Gallery

## 1. Role and objective

Act as a senior full-stack developer, creative frontend engineer, Three.js specialist, and UI/UX designer.

Help me build a complete, functional, visually immersive personal memory portfolio website called **MEMORIA**.

The purpose of this website is to preserve my personal memories, photographs, experiences, friendships, travel stories, achievements, and important life events in a digital archive that I can continue using for many years.

This must not look like a traditional portfolio, photo album, blog, or social media website. Instead, it should feel like an interactive digital exhibition of my life.

## 2. Core website concept

Create a full-screen, infinite, draggable 3D floating photography gallery.

Photographs should exist as individual objects floating in a virtual 3D environment, positioned at different horizontal, vertical, and depth coordinates.

Users should be able to explore the gallery naturally by dragging the screen in any direction.

The experience should feel like exploring an endless universe of personal memories.

The gallery itself must be the homepage and the primary experience of the website.

## 3. Technology stack

Use the following technologies:

- Backend: Python 3 and Flask
- Database: SQLite
- 3D rendering: Three.js with WebGL
- Frontend: HTML5, CSS3, and vanilla JavaScript
- Template engine: Jinja2
- Image processing: Pillow
- Animation: GSAP if necessary
- Authentication: Flask-Login or secure Flask session-based authentication
- Database access: Python sqlite3

Avoid unnecessary frameworks and dependencies.

Do not use React, Next.js, Vue, Angular, MongoDB, Firebase, or a Node.js backend.

The project should be lightweight, maintainable, and easy to run locally on my computer.

## 4. Infinite 3D gallery requirements

This is the most important component of the entire project.

### 4.1 Three.js environment

Create a proper Three.js scene containing:

- Perspective camera
- WebGL renderer
- Responsive full-screen canvas
- Photograph planes with image textures
- Different X, Y, and Z positions
- Multiple depth layers
- Optimized rendering loop
- Subtle atmospheric effects where appropriate

Use real 3D geometry rather than simply creating a flat CSS image grid.

### 4.2 Infinite navigation

Implement an infinite gallery that can be dragged horizontally, vertically, and diagonally.

Requirements:

- No visible boundaries.
- No traditional page scrolling.
- No fixed carousel structure.
- No visible end to the gallery.
- Seamless image recycling or spatial wrapping.
- Reposition existing objects outside the viewport rather than continuously creating new objects.
- Avoid visible jumps, flickering, or sudden changes when objects wrap around.

The gallery should feel continuous even when the underlying number of photographs is finite.

### 4.3 Dragging and movement

Implement custom pointer-based camera or gallery movement.

Support:

- Mouse click and drag.
- Trackpad interaction.
- Touchscreen dragging.
- Horizontal and vertical panning.
- Smooth acceleration and deceleration.
- Momentum-based movement.
- Inertia after releasing the mouse.
- Adjustable movement sensitivity.
- Smooth interpolation using lerp or frame-rate-independent damping.

Dragging should move the user through the gallery rather than rotate the entire gallery like a globe.

The movement should feel fluid, premium, natural, and cinematic.

### 4.4 Depth and parallax

Photographs should be placed at different depths in the 3D scene.

When dragging:

- Nearby photographs should appear to move faster.
- Distant photographs should appear to move slower.
- Nearby photographs should appear larger.
- Distant photographs should appear smaller.

Use perspective and depth to create a convincing floating effect.

Keep photographs reasonably oriented toward the camera so that they remain readable and visually attractive.

### 4.5 Photograph arrangement

Create a balanced but organic arrangement of photographs.

Requirements:

- Mixed portrait and landscape photographs.
- Preserve original image aspect ratios.
- Different photograph sizes.
- Different depth positions.
- Slightly irregular spacing.
- Minimal unnecessary overlap.
- No rigid rectangular grid appearance.
- Deterministic positioning so photographs do not randomly change positions on every page reload.

Use a spatial layout algorithm with controlled randomness.

The arrangement should feel like a curated photography exhibition rather than a collection of randomly scattered images.

### 4.6 Zoom functionality

Implement smooth zoom controls.

Support:

- Mouse wheel zoom.
- Trackpad zoom.
- Mobile pinch-to-zoom.
- Optional plus and minus interface buttons.
- Reset camera position.

Set sensible minimum and maximum zoom limits.

Zooming should feel like moving closer to or farther away from the photographs.

### 4.7 Hover interactions

When hovering over a photograph:

- Apply a subtle scale animation.
- Increase visual emphasis.
- Display the memory title or date.
- Change the cursor appropriately.
- Optionally dim nearby photographs slightly.

Avoid excessive glow, large borders, or distracting animation effects.

### 4.8 Photograph selection

Use Three.js Raycaster to detect photograph selection.

Distinguish between clicking and dragging so that a photograph does not accidentally open when the user is navigating.

When a photograph is clicked:

1. Smoothly focus on the selected photograph.
2. Pause or reduce gallery movement.
3. Dim or blur the surrounding interface where appropriate.
4. Open a memory detail overlay.
5. Display the original photograph in high quality.
6. Display its associated information.

The memory detail overlay should contain:

- Photograph
- Title
- Date
- Location
- Category
- Personal story or description
- Optional tags
- Close button

When closing the overlay, smoothly return to the previous gallery position.

Support the Escape key for closing the overlay.

## 5. Visual design direction

The website should have a premium, cinematic, nostalgic, minimalist, editorial design.

Take inspiration from high-end creative developer portfolios, immersive WebGL websites, digital art exhibitions, and contemporary photography galleries.

Do not copy another website directly.

### Color palette

- Primary background: #090B10
- Secondary background: #14161C
- Primary text: #F1EDE4
- Secondary text: #92949C
- Accent color: #C6A477

### Typography

- Headings: Cormorant Garamond or a similar elegant serif font.
- Interface text: Inter or a similar clean sans-serif font.

### Design principles

- Full-screen immersive experience.
- Generous negative space.
- Minimal interface elements.
- Elegant typography.
- Subtle transitions.
- Smooth cinematic motion.
- Photography-focused composition.
- No unnecessary gradients.
- No excessive glassmorphism.
- No generic Bootstrap dashboard appearance.
- No excessive rounded cards.
- No distracting decorative elements.

The photographs should be the main visual focus.

## 6. Homepage interface

Create a minimal interface over the 3D canvas.

Top-left:

- MEMORIA wordmark.
- Small subtitle: "A life in fragments."

Top-right:

- Archive
- Filter
- About
- Admin access

Bottom-left:

- Small instruction: "Drag to explore."
- Optional memory count.

Bottom-right:

- Zoom in
- Zoom out
- Reset view
- Optional fullscreen button

The interface should remain fixed while the user explores the gallery.

Keep navigation compact and unobtrusive.

Add a subtle loading screen while the initial photograph textures are loading.

The loading screen should disappear smoothly once the gallery is ready.

## 7. Backend architecture

Use Python Flask to manage the application, database, authentication, media uploads, and API endpoints.

Keep backend logic separate from frontend rendering logic.

Flask should provide memory data as JSON through REST-style API endpoints.

Three.js should fetch the memory data dynamically and generate the gallery from the returned data.

Do not hardcode actual memory records inside JavaScript.

When I upload a new memory through the admin dashboard, it should automatically become available in the gallery without requiring manual code changes.

## 8. SQLite database

Create a SQLite database with the following initial structure.

### Memories table

- id: INTEGER PRIMARY KEY AUTOINCREMENT
- title: TEXT NOT NULL
- description: TEXT
- image_path: TEXT NOT NULL
- thumbnail_path: TEXT
- memory_date: TEXT
- location: TEXT
- category: TEXT
- tags: TEXT
- is_private: INTEGER DEFAULT 1
- is_favorite: INTEGER DEFAULT 0
- created_at: DATETIME DEFAULT CURRENT_TIMESTAMP
- updated_at: DATETIME

### Users table

- id: INTEGER PRIMARY KEY AUTOINCREMENT
- username: TEXT UNIQUE NOT NULL
- password_hash: TEXT NOT NULL
- created_at: DATETIME DEFAULT CURRENT_TIMESTAMP

Use parameterized SQL queries.

Automatically initialize the database when required.

Do not store passwords in plain text.

Store image files in dedicated upload directories and save their relative paths in SQLite instead of storing large image binaries inside the database.

Generate gallery positions algorithmically using memory IDs or another deterministic seed.

## 9. API endpoints

Implement the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Render the gallery |
| GET | /api/memories | Retrieve authorized memories |
| GET | /api/memories/<id> | Retrieve a single memory |
| POST | /api/memories | Create a memory |
| PUT | /api/memories/<id> | Update a memory |
| DELETE | /api/memories/<id> | Delete a memory |
| GET | /media/<filename> | Serve authorized media |
| GET | /admin | Admin dashboard |
| GET/POST | /login | Authentication |
| POST | /logout | End authenticated session |

Support filtering memories by:

- Year
- Category
- Location
- Tags
- Favorites

Return appropriate HTTP status codes and meaningful JSON error responses.

Protect private data and all administrative endpoints through server-side authorization.

## 10. Admin dashboard

Create a simple, private admin dashboard where I can manage my memories without editing the source code.

The dashboard should support:

- Uploading photographs.
- Adding memory titles.
- Writing personal stories.
- Selecting memory dates.
- Adding locations.
- Selecting categories.
- Adding tags.
- Marking memories as favorites.
- Setting public or private visibility.
- Editing existing memories.
- Deleting memories with confirmation.
- Previewing uploaded photographs.
- Searching existing memories.
- Viewing total memory count.

Suggested categories:

- Family
- Friends
- Travel
- Childhood
- Education
- Achievements
- Relationships
- Daily Life
- Special Moments
- Other

The dashboard should follow the same visual design system as the gallery but prioritize usability.

## 11. Image upload and optimization

Support common image formats:

- JPEG
- PNG
- WebP

When uploading a photograph:

1. Validate the file type and actual image contents.
2. Validate file size.
3. Generate a unique and secure filename.
4. Preserve the original photograph.
5. Generate an optimized thumbnail using Pillow.
6. Correct image orientation using EXIF orientation data.
7. Save the file paths and metadata in SQLite.

Use optimized thumbnails as Three.js textures.

Load the original high-resolution photograph only when opening the memory detail overlay.

Preserve original aspect ratios.

Keep private media outside publicly accessible static directories.

Handle upload failures gracefully and avoid leaving orphaned files.

## 12. Performance requirements

The gallery should remain responsive as the number of memories grows.

Implement:

- Lazy texture loading.
- Texture caching.
- Frustum culling.
- Object recycling.
- Efficient image thumbnails.
- Limited active mesh count.
- Proper disposal of unused geometries, materials, and textures.
- Device pixel ratio limits.
- Responsive rendering resolution.
- Frame-rate-independent animation.
- Optimized mobile rendering.
- Graceful loading and error states.

Design the architecture to support hundreds or potentially thousands of stored photographs without loading all full-resolution images simultaneously.

Aim for smooth rendering on modern desktop computers and mobile devices.

Provide a simple non-WebGL fallback gallery if WebGL is unavailable.

Respect the user's reduced-motion preference.

## 13. Privacy and security

This website is primarily a personal archive, so privacy is extremely important.

Requirements:

- Private memories by default.
- Secure password hashing.
- Session-based authentication.
- CSRF protection for state-changing requests.
- Server-side authorization.
- Secure media access.
- Upload validation.
- Protection against path traversal.
- Parameterized SQL queries.
- Environment variables for secret keys.
- Appropriate session cookie settings.
- No sensitive information in frontend source code.
- No hardcoded passwords.
- No public exposure of private photographs.
- No third-party analytics or tracking.

Ensure private memory information and media cannot be accessed simply by guessing their URLs.

Initially run the website locally. Do not expose the Flask development server publicly.

## 14. Project folder structure

Organize the project as follows:

```text
memoria/
│
├── app.py
├── config.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── instance/
│   └── memories.db
│
├── routes/
│   ├── __init__.py
│   ├── gallery.py
│   ├── memories.py
│   ├── auth.py
│   └── admin.py
│
├── services/
│   ├── __init__.py
│   ├── image_service.py
│   └── memory_service.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── admin.html
│   ├── login.html
│   └── error.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── gallery.css
│   │   └── admin.css
│   │
│   ├── js/
│   │   ├── main.js
│   │   ├── gallery.js
│   │   ├── controls.js
│   │   ├── layout.js
│   │   ├── textures.js
│   │   ├── animations.js
│   │   ├── api.js
│   │   └── admin.js
│   │
│   └── assets/
│
├── uploads/
│   ├── originals/
│   └── thumbnails/
│
├── scripts/
│   ├── seed_demo.py
│   ├── create_admin.py
│   └── backup.py
│
├── tests/
│
└── backups/
```

You may simplify this structure if appropriate, but maintain separation of concerns.

## 15. Development phases

Do not attempt to implement everything at once.

Build the project incrementally in the following order.

### Phase 1: Project foundation

- Initialize project directories.
- Create Python virtual environment instructions.
- Install dependencies.
- Configure Flask.
- Initialize SQLite.
- Create base HTML templates.
- Set up frontend dependencies.

### Phase 2: Core 3D gallery engine

Prioritize this phase above all other features.

- Initialize Three.js.
- Create the full-screen scene.
- Configure the camera.
- Generate sample photograph planes.
- Implement infinite spatial wrapping.
- Implement horizontal and vertical dragging.
- Implement inertia and damping.
- Implement depth and parallax.
- Implement zoom.
- Implement responsive rendering.

Use local placeholder images or generated placeholder textures initially.

Ensure the gallery feels visually impressive and functions correctly before continuing.

### Phase 3: Gallery interactions

- Implement hover effects.
- Implement Raycaster-based selection.
- Distinguish dragging from clicking.
- Implement smooth photograph focus.
- Create memory detail overlay.
- Implement reset controls.
- Add mobile touch gestures.
- Add loading animations.

### Phase 4: Database integration

- Create database functions.
- Implement memory API endpoints.
- Fetch memory records dynamically.
- Generate photograph textures from uploaded thumbnails.
- Display associated memory information.
- Implement category and year filtering.

### Phase 5: Admin and authentication

- Create login system.
- Create admin dashboard.
- Implement image uploads.
- Implement thumbnail generation.
- Implement create, read, update, and delete functionality.
- Implement private media authorization.

### Phase 6: Optimization and testing

- Optimize memory usage.
- Optimize texture loading.
- Test mobile responsiveness.
- Test infinite dragging.
- Test photograph selection.
- Test API endpoints.
- Test authentication.
- Test upload validation.
- Test private memory access.
- Fix visual and functional bugs.

### Phase 7: Documentation and preservation

- Create a complete README.
- Document installation instructions.
- Document how to run the website locally.
- Document how to add memories.
- Document how to create an administrator account.
- Implement database and media backups.
- Document backup restoration.
- Explain future deployment options.

## 16. Coding standards

Follow these rules throughout development:

- Write complete, working code.
- Use meaningful variable and function names.
- Keep functions modular.
- Avoid unnecessary complexity.
- Avoid duplicated logic.
- Add comments for complex algorithms.
- Use consistent naming conventions.
- Handle errors properly.
- Use modern JavaScript modules.
- Pin compatible dependency versions.
- Do not leave important functionality as TODO comments.
- Do not use pseudocode in place of required implementation.
- Do not silently remove requested functionality.
- Do not introduce additional frameworks without explaining why.
- Preserve existing working features when making changes.
- Keep private data and credentials out of Git.

## 17. Acceptance criteria

The first complete version is successful when:

- The website launches locally using Python.
- The homepage displays a full-screen Three.js gallery.
- Photographs float at different depths.
- The gallery can be dragged continuously in any direction.
- Movement has smooth inertia.
- Image wrapping happens without obvious jumps.
- Zooming works correctly.
- Photographs can be clicked to reveal their stories.
- New photographs can be uploaded through the admin dashboard.
- Uploaded memories persist after restarting the application.
- Memories can be edited and deleted.
- Private memories and media are properly protected.
- The website works on desktop and mobile.
- The application does not continuously increase its object count or memory usage during navigation.
- Database and photograph backups can be created and restored.

## 18. Instructions for starting development

First, inspect the current workspace and identify any existing files.

Then:

1. Summarize your understanding of the project.
2. Propose the implementation architecture.
3. Identify any technical challenges.
4. Create a development checklist.
5. Create the necessary project files.
6. Implement Phase 1.
7. Implement the initial working version of Phase 2.
8. Provide exact terminal commands for running the project.
9. Test the implementation where possible.
10. Report what is working, what remains incomplete, and any errors encountered.

Work incrementally and verify each phase before moving to the next.

The highest priority is the infinite draggable 3D floating gallery experience. Do not replace it with a traditional grid, carousel, blog, or static photography portfolio.

The final product should feel like a personal universe of memories: immersive, elegant, smooth, emotional, private, and timeless.

**Project name: MEMORIA**

**Tagline: Some moments deserve to live forever.**

Begin development now.