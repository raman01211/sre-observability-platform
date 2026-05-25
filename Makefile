.PHONY: up down dashboard alert-test logs clean

up:
	docker-compose up -d

down:
	docker-compose down

dashboard:
	open http://localhost:3000

alert-test:
	curl -X POST -H "Content-Type: application/json" \
	  -d '[{"labels":{"alertname":"TestAlert","severity":"critical","service":"test"}}]' \
	  http://localhost:9093/api/v1/alerts

logs:
	docker-compose logs -f

clean:
	docker-compose down -v --rmi all --remove-orphans
