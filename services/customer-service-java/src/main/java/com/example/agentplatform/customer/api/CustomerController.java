package com.example.agentplatform.customer.api;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

@RestController
@RequestMapping("/api/v1/customers")
@Validated
public class CustomerController {
    private final Map<String, CustomerResponse> demoStore = new ConcurrentHashMap<>();

    @GetMapping("/{customerId}")
    public CustomerResponse getCustomer(@PathVariable String customerId) {
        CustomerResponse response = demoStore.get(customerId);
        if (response == null) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Customer not found");
        }
        return response;
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public CustomerResponse createCustomer(@RequestBody CreateCustomerRequest request) {
        String id = UUID.randomUUID().toString();
        CustomerResponse response = new CustomerResponse(id, request.displayName());
        demoStore.put(id, response);
        return response;
    }

    public record CreateCustomerRequest(
        @NotBlank @Size(max = 120) String displayName
    ) {}

    public record CustomerResponse(String customerId, String displayName) {}
}
