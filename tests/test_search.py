from jobfeed.feed import load, search, fresher_feed

def test_search_filters_and_sorts():
    jobs = load("data/jobs.json")
    r = search(jobs, city="pune", role_contains="ANALYST")
    assert r and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert len(search(jobs)) == len(fresher_feed(jobs))
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))
