#!/bin/bash
# Makefile helper functions
# This script contains reusable functions for complex Makefile operations

# Only set strict mode when script is executed directly, not when sourced
if [ "${BASH_SOURCE[0]}" = "${0}" ]; then
    set -euo pipefail
fi

# Check if database and vector store already have data
# Usage: check_data_exists
# Exit codes:
#   0 = Data exists and is fresh
#   1 = Data doesn't exist or is stale
#   2 = Error checking data
check_data_exists() {
    local plan_count
    local vector_count
    local collection_name="${COLLECTION_NAME:-noteplan_files_collection}"
    
    # Check if plans table exists and has data
    plan_count=$(docker compose exec -T postgres psql -U knowledge -d knowledge_workflow -t -c "SELECT COUNT(*) FROM plans;" 2>/dev/null | tr -d ' \n')
    
    if [ -z "$plan_count" ] || [ "$plan_count" = "0" ]; then
        echo "⚠️  No plans found in database" >&2
        return 1
    fi
    
    # Check if vector store collection exists and has points
    vector_count=$(docker compose exec -T qdrant curl -s "http://localhost:6333/collections/$collection_name" 2>/dev/null | grep -o '"points_count":[0-9]*' | grep -o '[0-9]*' | head -1)
    
    if [ -z "$vector_count" ] || [ "$vector_count" = "0" ]; then
        echo "⚠️  No vectors found in collection $collection_name" >&2
        return 1
    fi
    
    echo "✅ Data exists: $plan_count plans, $vector_count vectors"
    return 0
}

# Check service health status and optionally wait for services to be healthy
# Usage: check_service_health [service1] [service2] ... [--wait] [--timeout SECONDS]
# Exit codes:
#   0 = All services are healthy
#   1 = Services are running but not healthy
#   2 = Services need to be started
check_service_health() {
    local timeout="${TIMEOUT:-60}"
    local wait_for_healthy=false
    local services=()
    
    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            --wait)
                wait_for_healthy=true
                shift
                ;;
            --timeout)
                timeout="$2"
                shift 2
                ;;
            *)
                services+=("$1")
                shift
                ;;
        esac
    done
    
    # If no services specified, check common services
    if [ ${#services[@]} -eq 0 ]; then
        services=("postgres" "qdrant" "neo4j" "claude-agent")
    fi
    
    # Function to check if a service is running
    is_service_running() {
        local service=$1
        if docker compose ps "$service" 2>/dev/null | grep -qE "(Up|Running)"; then
            return 0
        fi
        return 1
    }
    
    # Function to check if a service is healthy
    is_service_healthy() {
        local service=$1
        if docker compose ps "$service" 2>/dev/null | grep -q "healthy"; then
            return 0
        fi
        return 1
    }
    
    # Function to wait for service to be healthy
    wait_for_service_healthy() {
        local service=$1
        local timeout=$2
        local elapsed=0
        
        echo "⏳ Waiting for $service to be healthy (timeout: ${timeout}s)..." >&2
        
        while [ $elapsed -lt $timeout ]; do
            if is_service_healthy "$service"; then
                echo "✅ $service is healthy" >&2
                return 0
            fi
            sleep 2
            elapsed=$((elapsed + 2))
        done
        
        echo "❌ $service did not become healthy within ${timeout}s" >&2
        return 1
    }
    
    # Check each service
    local all_healthy=true
    local needs_start=()
    
    for service in "${services[@]}"; do
        if is_service_running "$service"; then
            if is_service_healthy "$service"; then
                echo "✅ $service is running and healthy" >&2
            else
                echo "⚠️  $service is running but not healthy" >&2
                if [ "$wait_for_healthy" = true ]; then
                    if ! wait_for_service_healthy "$service" "$timeout"; then
                        all_healthy=false
                    fi
                else
                    all_healthy=false
                fi
            fi
        else
            echo "⚠️  $service is not running" >&2
            needs_start+=("$service")
            all_healthy=false
        fi
    done
    
    # Return exit code based on health status
    if [ "$all_healthy" = true ]; then
        return 0
    else
        # If we have services that need to start, return special exit code
        if [ ${#needs_start[@]} -gt 0 ]; then
            return 2  # Services need to be started
        else
            return 1  # Services are running but not healthy
        fi
    fi
}

# Main dispatcher - call functions by name
# Usage: makefile_helper FUNCTION_NAME [args...]
main() {
    local function_name="${1:-}"
    shift || true
    
    case "$function_name" in
        check_data_exists)
            check_data_exists "$@"
            ;;
        check_service_health)
            check_service_health "$@"
            ;;
        *)
            echo "Unknown function: $function_name" >&2
            echo "Available functions: check_data_exists, check_service_health" >&2
            return 1
            ;;
    esac
}

# If script is executed directly (not sourced), run main
if [ "${BASH_SOURCE[0]}" = "${0}" ]; then
    main "$@"
fi
