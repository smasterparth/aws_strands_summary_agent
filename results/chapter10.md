# Chapter 10 Summary: Bearer Authentication in FastMCP

## Overview
This chapter explains how to configure FastMCP clients to use bearer authentication with access tokens, particularly useful for service accounts, API keys, and non-interactive authentication scenarios.

## Key Points
- Bearer tokens are JWTs used in the Authorization header with the Bearer scheme
- Tokens can be provided directly to the `auth` parameter in `Client` or transport instances
- FastMCP automatically adds the "Bearer" prefix when a string token is provided
- The explicit `BearerAuth` helper class is available for more control
- Custom headers can be set for servers requiring non-standard authentication

## Implementation Methods
1. Direct token usage with Client
2. Token with transport instances
3. Using the BearerAuth helper class
4. Custom headers for non-standard authentication

The chapter includes code examples for each implementation approach.