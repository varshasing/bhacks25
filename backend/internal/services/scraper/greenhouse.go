package scraper

import (
	"fmt"
	"net/http"
	"strings"

	"github.com/PuerkitoBio/goquery"
)

// GreenhouseScraper is a simple struct type that implements Scraper.
type GreenhouseScraper struct{}

// CanHandle returns true for greenhouse URLs.
func (s *GreenhouseScraper) CanHandle(url string) bool {
	return strings.Contains(url, "greenhouse.io")
}

// Scrape fetches the page and extracts title, company, and description.
func (s *GreenhouseScraper) Scrape(url string) (*JobContent, error) {
	resp, err := http.Get(url)
	if err != nil {
		return nil, fmt.Errorf("greenhouse: http get error: %w", err)
	}
	defer resp.Body.Close()

	if resp.StatusCode != 200 {
		return nil, fmt.Errorf("greenhouse: non-200 status: %d", resp.StatusCode)
	}

	doc, err := goquery.NewDocumentFromReader(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("greenhouse: parse error: %w", err)
	}

	title := strings.TrimSpace(doc.Find("h1").First().Text())

	// Try many possible selectors for description; fallback to largest block
	var desc string
	// common greenhouse content class (but not guaranteed stable)
	if html, err := doc.Find(".content").Html(); err == nil && strings.TrimSpace(html) != "" {
		desc = cleanHTML(html)
	}
	if desc == "" {
		// fallback: look for divs with keyword headings
		doc.Find("div").EachWithBreak(func(i int, s *goquery.Selection) bool {
			t := strings.ToLower(s.Text())
			if strings.Contains(t, "company overview") || strings.Contains(t, "position overview") || strings.Contains(t, "what you'll do") {
				if h, err := s.Html(); err == nil {
					desc = cleanHTML(h)
					return false // stop iteration
				}
			}
			return true
		})
	}
	if desc == "" {
		// final fallback: largest text-containing node
		longest := ""
		doc.Find("div, section, article").Each(func(i int, s *goquery.Selection) {
			txt := strings.TrimSpace(s.Text())
			if len(txt) > len(longest) {
				longest = txt
			}
		})
		desc = longest
	}

	// Try to infer company from URL like "https://<company>.greenhouse.io/..."
	company := ""
	if parts := strings.Split(url, "."); len(parts) > 0 {
		// parts[0] is something like "https://allencontrolsystems"
		if len(parts) > 0 {
			p0 := strings.Split(parts[0], "//")
			if len(p0) > 1 {
				company = p0[1]
			} else {
				company = parts[0]
			}
		}
	}

	return &JobContent{
		Title:       title,
		Company:     strings.TrimSpace(company),
		Description: strings.TrimSpace(desc),
		URL:         url,
	}, nil
}
