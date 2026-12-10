package handler

import (
	sduiserver "github.com/abeta-dev/kmp/bff/pkg/sdui/server"
	"github.com/gin-gonic/gin"
)

const defaultCacheControl = "public, max-age=15"

// ETagMiddleware computes a SHA-256 ETag over successful GET/HEAD responses, honors
// If-None-Match with 304 Not Modified, enforces auth-safe Cache-Control downgrade,
// and bypasses 304 on X-Client-App-Version mismatch.
func ETagMiddleware() gin.HandlerFunc {
	return sduiserver.ETagMiddleware(sduiserver.ETagConfig{
		CacheControl: defaultCacheControl,
	})
}
