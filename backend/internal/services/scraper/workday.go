package scraper

import (
	"encoding/json"
	"fmt"
	"net/http"
	"strings"

	"github.com/PuerkitoBio/goquery"
)

type WorkdayScraper struct{}

func (WorkdayScraper) CanHandle(url string) bool {
	return strings.Contains(url, "workday")
}

func (WorkdayScraper) Scrape(url string) (*JobContent, error) {
	resp, err := http.Get(url)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("failed to fetch page: %s", resp.Status)
	}

	doc, err := goquery.NewDocumentFromReader(resp.Body)
	if err != nil {
		return nil, err
	}

	var job JobContent

	doc.Find("script[type='application/ld+json']").Each(func(i int, s *goquery.Selection) {
		var data map[string]interface{}
		if err := json.Unmarshal([]byte(s.Text()), &data); err == nil {
			if data["@type"] == "JobPosting" {
				job.Title = fmt.Sprint(data["title"])
				job.Description = cleanHTML(fmt.Sprint(data["description"]))
				job.Company = fmt.Sprint(data["hiringOrganization"].(map[string]interface{})["name"])
				job.URL = url
			}
		}
	})

	if job.Title == "" {
		return nil, fmt.Errorf("could not extract job data")
	}
	return &job, nil
}
