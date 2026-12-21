module github.com/NickGhignatti/ambitwin/server/claims-gateway

go 1.27.1

require (
	github.com/go-jose/go-jose/v4 v4.1.8 // indirect
	golang.org/x/oauth2 v0.36.0 // indirect
	golang.org/x/time v0.15.0 // indirect
)

require (
	github.com/MicahParks/jwkset v0.13.0
	github.com/MicahParks/keyfunc/v3 v3.9.2
	github.com/NickGhignatti/ambitwin/server/auth-contracts v0.0.0
	github.com/NickGhignatti/ambitwin/server/auth-middleware v0.0.0
	github.com/coreos/go-oidc/v3 v3.22.0
	github.com/go-chi/chi/v5 v5.5.0
	github.com/golang-jwt/jwt/v5 v5.4.0
	github.com/google/uuid v1.6.0
)

replace github.com/NickGhignatti/ambitwin/server/auth-contracts => ../libs/auth-contracts

replace github.com/NickGhignatti/ambitwin/server/auth-middleware => ../libs/auth-middleware
