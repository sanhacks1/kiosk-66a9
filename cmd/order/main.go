package main

import (
	"fmt"

	"github.com/sanhacks1/ratekit-586f"
)

func main() {
	// same limit as in ratekit
	if ratekit.MaxOrder != 1 {
		panic("limit changed")
	}
	fmt.Println(ratekit.Fee(100))
}
