// Package handler implements the Gin HTTP transport layer for the Abeta Layout Engine
// (runtime KMP-compatible SDUI resolution, Studio CMS API, OpenAPI/Scalar docs, and embedded Studio SPA).
package handler

import (
	sduiserver "github.com/abeta-dev/kmp/bff/pkg/sdui/server"
	"github.com/gin-gonic/gin"
)

// CompressionMiddleware negotiates pooled Brotli ("br", LGWin=18, quality 4) or gzip ("gzip")
// response compression with an 8 MiB buffer cap, skipping /metrics, SSE streams, and HEAD requests.
func CompressionMiddleware() gin.HandlerFunc {
	return sduiserver.CompressionMiddleware()
}
