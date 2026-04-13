from exporter import Exporter

data = [
    {
        "name": "Test Roofing Co",
        "phone": "123-456-7890",
        "website": "https://example.com",
        "rating": "4.5",
        "maps_link": "https://maps.google.com",
    }
]

exporter = Exporter()
exporter.export(data, "test_leads.csv")
