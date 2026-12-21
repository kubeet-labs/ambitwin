module github.com/NickGhignatti/ambitwin/server/auth-policy

go 1.27.1

require (
	github.com/NickGhignatti/ambitwin/server/auth-contracts v0.0.0
	github.com/cedar-policy/cedar-go v1.9.4
)

require (
	github.com/go-json-experiment/json v1.27.2 // indirect
	golang.org/x/exp v0.0.0-20220921023135-46d9e7742f1e // indirect
)

replace github.com/NickGhignatti/ambitwin/server/auth-contracts => ../auth-contracts
