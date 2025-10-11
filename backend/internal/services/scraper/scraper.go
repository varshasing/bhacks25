package scraper

import (
	"fmt"
	"regexp"
	"strings"
)

// JobContent represents extracted fields from a job positing.
type JobContent struct {
	Title       string
	Company     string
	Description string
	URL         string
}

type Scraper interface {
	CanHandle(url string) bool
	Scrape(url string) (*JobContent, error)
}

var scrapers = []Scraper{
	&GreenhouseScraper{},
	&WorkdayScraper{},
}

// Select the appropriate scraper based on the URL.
func ScrapeJob(url string) (*JobContent, error) {
	for _, s := range scrapers {
		if s.CanHandle(url) {
			return s.Scrape(url)
		}
	}
	return nil, fmt.Errorf("no scraper available for URL: %s", url)
}

func cleanHTML(input string) string {
	re := regexp.MustCompile(`<[^>]*>`)
	cleaned := re.ReplaceAllString(input, "")
	return strings.TrimSpace(cleaned)
}
