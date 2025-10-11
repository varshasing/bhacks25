package main

import (
	"fmt"
	"log"

	"github.com/varshasing/bhacks25/backend/internal/services/scraper"
)

func main() {
	url := "https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/Senior-Infrastructure-Security-Engineer---DGX-Cloud_JR2005588"

	job, err := scraper.ScrapeJob(url)
	if err != nil {
		log.Fatal(err)
	}

	fmt.Printf("Title: %s\nCompany: %s\n\n%s\n", job.Title, job.Company, job.Description)
}
