# AI Surveillance Platform

# Phase 6 -- Dashboard & Operations Enhancement (PRD)

**Version:** 1.0

## Goal

Transform the existing dashboard into a professional surveillance
control center by improving monitoring, event management, snapshot
handling, usability, and operational features.

------------------------------------------------------------------------

# Objectives

The platform should provide:

-   Better system monitoring
-   Better camera monitoring
-   Better event management
-   Better snapshot management
-   Better user experience
-   Better operational workflow
-   Better analytics visibility

------------------------------------------------------------------------

# 1. Dashboard Enhancement

## Current

Dashboard displays: - Statistics - Events - Cameras - Threat level

## New Features

### 1.1 System Status Panel

Display:

-   AI Model Status
-   GPU Status
-   CPU Usage
-   RAM Usage
-   Disk Usage
-   Database Status
-   Backend Status
-   Frontend Status
-   API Status

Refresh every 2 seconds.

### 1.2 AI Performance Panel

Display:

-   Detection Latency
-   Average Inference Time
-   Current FPS
-   Average FPS
-   Dropped Frames
-   Frames Processed
-   Detections Today
-   Detection Accuracy (if available)

### 1.3 Camera Health Panel

Each camera should display:

-   Online / Offline
-   FPS
-   Resolution
-   Current Stream
-   Last Detection
-   Connection Time
-   Reconnect Count
-   Signal Strength (if available)

### 1.4 Interactive Dashboard Cards

Cards become clickable.

Examples:

-   Critical Alerts → Events page filtered to Critical
-   Camera Count → Cameras page
-   Snapshots → Snapshot Gallery

### 1.5 Recent Activity Feed

Example:

-   Weapon detected
-   Smoke detected
-   Camera disconnected

Each entry should include: - Time - Camera - Threat Level

### 1.6 Notification Center

Display:

-   New detections
-   Camera offline
-   Snapshot saved
-   Backend restarted
-   Settings changed

Unread notification count should be shown.

------------------------------------------------------------------------

# 2. Event Management

## Required Features

### Event Status Workflow

NEW → ACKNOWLEDGED → CLOSED

### Features

-   Acknowledge Event
-   Close Event
-   Delete Event
-   Bulk Delete
-   Confirmation Dialog

### Event Details Modal

Display:

-   Snapshot
-   Timestamp
-   Camera
-   Confidence
-   Threat Level
-   Bounding Box
-   Notes
-   Status
-   Available Actions

### Event Notes

Allow security operators to save notes for each event.

### Export

Support:

-   CSV
-   PDF
-   JSON

Support export by date range.

### Filters

-   Camera
-   Threat
-   Confidence
-   Date
-   Status
-   Object Class

### Sorting

-   Newest
-   Oldest
-   Highest Confidence
-   Lowest Confidence
-   Threat Level

### Pagination

Support:

-   10
-   25
-   50
-   100

Events per page.

------------------------------------------------------------------------

# 3. Snapshot Management

## Required Features

-   Full Screen Preview
-   Zoom
-   Download
-   Delete
-   Multi Delete

### Search

Search by:

-   Camera
-   Threat
-   Filename
-   Date

### Filters

-   Today
-   Yesterday
-   This Week
-   This Month
-   Critical
-   Weapon
-   Smoke
-   Fire

### Pagination

Support:

-   12
-   24
-   48

Snapshots per page.

### Storage Information

Display:

-   Total Snapshots
-   Storage Used
-   Remaining Storage

### Auto Cleanup

Delete snapshots older than:

-   7 Days
-   30 Days
-   90 Days

Configurable from settings.

------------------------------------------------------------------------

# 4. Camera Operations

Implement:

-   Camera Preview
-   Reconnect
-   Restart Stream
-   Enable
-   Disable
-   Connection Status
-   Last Frame Time
-   Camera Uptime
-   Frame Rate

### Camera Diagnostics

Display:

-   Connected
-   Latency
-   Dropped Frames
-   Reconnect Count
-   Resolution
-   Codec

------------------------------------------------------------------------

# 5. Global Search

Search across:

-   Events
-   Snapshots
-   Cameras
-   Threats
-   Object Classes

------------------------------------------------------------------------

# 6. Real-Time Notifications

Trigger notifications for:

-   Weapon Detection
-   Fire Detection
-   Smoke Detection
-   Camera Offline

Notification methods:

-   Browser Notification
-   Sound Alert
-   Dashboard Popup
-   Notification History

------------------------------------------------------------------------

# 7. Performance Monitoring

Display live:

-   CPU %
-   GPU %
-   RAM %
-   VRAM %
-   Disk Usage
-   Database Size
-   Snapshot Count
-   Network Status
-   FPS

------------------------------------------------------------------------

# 8. UI Improvements

Implement:

-   Improved Dark Mode
-   Skeleton Loading
-   Better Loading Animations
-   Error Banners
-   Retry Buttons
-   Toast Notifications
-   Responsive Tables
-   Keyboard Shortcuts

------------------------------------------------------------------------

# 9. User Experience

Implement:

-   Loading Indicators
-   Refresh Animation
-   Last Updated Timestamp
-   Connection Indicator
-   Offline Mode
-   Automatic Retry

------------------------------------------------------------------------

# 10. Backend APIs

Implement:

-   GET /system/status
-   GET /performance
-   GET /notifications
-   POST /events/{id}/acknowledge
-   POST /events/{id}/close
-   DELETE /events/{id}
-   DELETE /snapshots/{id}
-   GET /storage
-   GET /camera/{id}/diagnostics
-   POST /camera/{id}/restart

------------------------------------------------------------------------

# 11. Database Changes

## Events

Add:

-   status
-   notes
-   reviewed_by
-   reviewed_at

## Snapshots

Add:

-   deleted
-   file_size
-   resolution

## Notifications

Create table:

-   id
-   title
-   message
-   type
-   timestamp
-   read

------------------------------------------------------------------------

# 12. Acceptance Criteria

Phase 6 is complete when:

-   Dashboard updates live.
-   Performance metrics are accurate.
-   Camera health is visible.
-   Events can be acknowledged, closed, deleted, filtered, sorted, and
    exported.
-   Snapshots support preview, download, deletion, search, filters, and
    pagination.
-   Notifications work correctly.
-   Storage usage is displayed.
-   APIs are stable.
-   UI remains responsive with multiple cameras.

------------------------------------------------------------------------

# Deliverables

## Frontend

-   Enhanced Dashboard
-   Notification Center
-   Performance Panel
-   Improved Camera Management
-   Advanced Events Page
-   Advanced Snapshot Gallery
-   Global Search
-   Responsive UI

## Backend

-   Monitoring APIs
-   Event Management APIs
-   Snapshot APIs
-   Notification Service
-   Camera Diagnostics
-   Performance Service

## Database

-   Extended Event Schema
-   Notification Table
-   Camera Health Metadata
-   Storage Metadata

------------------------------------------------------------------------

# Final Goal

Deliver a polished surveillance operations dashboard that feels like a
commercial security platform while maintaining clean architecture,
production-quality code, and seamless integration with the existing AI
detection pipeline.
