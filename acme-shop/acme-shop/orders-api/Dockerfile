# Build stage: Maven resolves dependencies and copies every jar next to the app jar
FROM maven:3.9-eclipse-temurin-17 AS build
WORKDIR /build
COPY pom.xml .
RUN mvn -B -q dependency:go-offline
COPY src ./src
RUN mvn -B -q package dependency:copy-dependencies -DskipTests

# Runtime stage: the jars stay visible on disk, so an image scan can find them
FROM eclipse-temurin:17-jdk
WORKDIR /app
COPY --from=build /build/target/dependency/ /app/
COPY --from=build /build/target/orders-api-1.0.0.jar /app/
EXPOSE 8081
CMD ["java", "-cp", "/app/*", "com.acme.orders.OrdersApi"]
