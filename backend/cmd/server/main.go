package main

import (
	"log"
	"os"

	"github.com/gin-gonic/gin"

	"github.com/varshasing/bhacks25/backend/internal/api"
	"github.com/varshasing/bhacks25/backend/internal/store"
)

func main() {
	// 1. Initialize the in-memory store
	store.ResumeStore.CreateResume()
	log.Println("In-memory Resume Store initialized.")

	// 2. Setup the Gin router
	router := gin.Default()

	// 3. Register API routes
	api.SetupRoutes(router)

	// 4. Run the server
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	log.Printf("Server starting on http://localhost:%s\n", port)
	log.Fatal(router.Run(":" + port))
}
