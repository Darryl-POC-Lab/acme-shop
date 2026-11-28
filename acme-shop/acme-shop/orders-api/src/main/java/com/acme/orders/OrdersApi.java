package com.acme.orders;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import org.apache.commons.collections.CollectionUtils;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Acme Shop orders service. Returns a fixed list of sample orders as JSON.
 * It never logs or parses user input.
 */
public class OrdersApi {

    private static final Logger LOG = LogManager.getLogger(OrdersApi.class);
    private static final ObjectMapper MAPPER = new ObjectMapper();

    public static void main(String[] args) throws IOException {
        String portValue = System.getenv("PORT");
        int port = portValue == null ? 8081 : Integer.parseInt(portValue);

        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/health", exchange -> send(exchange, "{\"status\":\"ok\"}".getBytes()));
        server.createContext("/orders", exchange -> {
            List<Map<String, Object>> orders = sampleOrders();
            if (CollectionUtils.isEmpty(orders)) {
                send(exchange, "[]".getBytes());
                return;
            }
            send(exchange, MAPPER.writeValueAsBytes(orders));
        });
        server.start();
        LOG.info("Orders API started");
    }

    private static void send(HttpExchange exchange, byte[] body) throws IOException {
        exchange.getResponseHeaders().add("Content-Type", "application/json");
        exchange.sendResponseHeaders(200, body.length);
        try (OutputStream os = exchange.getResponseBody()) {
            os.write(body);
        }
    }

    private static List<Map<String, Object>> sampleOrders() {
        List<Map<String, Object>> orders = new ArrayList<>();
        orders.add(order(1001, "Trail Backpack", 2, 119.98));
        orders.add(order(1002, "Insulated Bottle", 5, 124.95));
        orders.add(order(1003, "Camp Stove", 1, 59.00));
        orders.add(order(1004, "Trail Backpack", 1, 59.99));
        orders.add(order(1005, "Headlamp", 3, 74.85));
        return orders;
    }

    private static Map<String, Object> order(int id, String item, int quantity, double total) {
        Map<String, Object> o = new LinkedHashMap<>();
        o.put("id", id);
        o.put("item", item);
        o.put("quantity", quantity);
        o.put("total", total);
        return o;
    }
}
