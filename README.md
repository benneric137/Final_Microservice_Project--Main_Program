# Final_Microservice_Project--Main_Program
Workout Tracking App

## Goal
The Workout Tracking App helps users record workouts, validate workout information, discover recommended exercises, search workout history, and save favorite workouts for future use.

## Main Features
Log workout sessions - Main Program
Search workout history - Microservice 2 (Search/Filter)
Validate workout data - Microservice 8 (Data Validation)
Get workout recommendations - Microservice 7 (Recommendation)
Save favorite workouts - Microservice 9 (Bookmark)

## Structure
workout-tracker-main/
│
├── app.py
├── workouts.json
├── requirements.txt
├── README.md
│
├── services/
│ ├── search_filter_service/
│ ├── recommendation_service/
│ ├── validation_service/
│ └── bookmark_service/

Each service runs independently on its own port.

## Architecture
Workout Tracker App (ran on localhost:3000)
|
HTTP Requests
|
Search :5001
Recommend :5002
Validation :5003
Bookmark :5004

 - The Main Program communicates through HTTP requests and JSON responses.
 - No direct function calls exist between the Main Program and microservices.

## Microservice 8: Data Validation Service
- BigPool Microservice
- Validates workout data before saving.
- Validates required fields
- Validates data formats

POST
{
"exercise": "Bench Press",
"duration": 45,
"calories": 350
}

Response
{
"status": "valid"
}

{
"status": "invalid",
"errors": [
"duration required",
"calories must be numeric"
]
}

## Microservice 7: Recommendation Service
- BigPool Microservice
- Provides personalized workout recommendations.

Request
{
"recent_workout": "Running"
}

Response
{
"recommendations": [
"Cycling",
"Jump Rope",
"Rowing"
]
}

## Microservice 9: Bookmark Service
- BigPool Microservice
- Allows users to save workouts for later access.

Request
{
"user": "Richard",
"workout": "Bench Press"
}

Response
{
"status": "saved",
"bookmark_id": 14
}
Retrieve

Request
{
"user": "Richard"
}

Response
{
"bookmarks": [
"Bench Press",
"Running"
]
}

## Microservice 2: Search/Filter Service
- SmallPool Microservice
- Allows searching workout history.

Request
{
"data": [
{
"exercise": "Bench Press",
"category": "Chest"
},
{
"exercise": "Running",
"category": "Cardio"
}
],
"search_term": "Run",
"filters": {
"category": "Cardio"
}
}

Response
{
"results": [
{
"exercise": "Running",
"category": "Cardio"
}
],
"count": 1
}

## Conclusion
This demonstrates a Workout Tracking App communicating with four independent microservices through HTTP requests and JSON responses. Each microservice provides a separate feature while remaining isolated from the Main Program.
Network request visible.
Search Service receives request.
Returns matching workout.
