def log_new_tickets(tickets, new_tickets):
    tickets.extend(new_tickets)

def resolve_tickets(tickets, num_to_resolve):
    resolved_list = []
    for i in range(num_to_resolve):
        if tickets:                 
            resolved_list.append(tickets.pop(0))  
    return resolved_list

def close_ticket(tickets, ticket_id):
    if ticket_id in tickets:
        tickets.remove(ticket_id)
        return True
    else:
        return False

def manage_tickets(initial_tickets, new_tickets_to_log, tickets_to_resolve, ticket_to_close):
    final_tickets_list = initial_tickets.copy()
    log_new_tickets(final_tickets_list, new_tickets_to_log)
    close_ticket(final_tickets_list, ticket_to_close)
    resolved_tickets_list = resolve_tickets(final_tickets_list, tickets_to_resolve)
    return final_tickets_list, resolved_tickets_list

initial = [4501, 4502, 4503, 4504]
new = [4505, 4506]
resolve_count = 2
close_id = 4502

print(f"\nOriginal list (before): {initial}")
final_state, resolved = manage_tickets(initial, new, resolve_count, close_id)
print("\n--- Test Case 1 Results ---")
print(f"final_state: {final_state}")
print(f"resolved: {resolved}")
print(f"\nOriginal list (should be unchanged):  {initial}")