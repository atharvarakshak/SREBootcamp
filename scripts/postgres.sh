docker run -d \
  --name student-db \
  -e POSTGRES_USER=student_user \
  -e POSTGRES_PASSWORD=student_pass \
  -e POSTGRES_DB=student_db \
  -p 5432:5432 \
  postgres:alpine
