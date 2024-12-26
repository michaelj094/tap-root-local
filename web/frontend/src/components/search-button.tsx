import { Button } from "./ui/button";
import { useState } from "react";
import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "./ui/dialog";
import * as VisuallyHidden from "@radix-ui/react-visually-hidden";

export default function SearchButton() {
    const [open, setOpen] = useState(false)
    const [query, setQuery] = useState("")

    return (
        <Dialog open={open} onOpenChange={setOpen}>
            <DialogTrigger>
                <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1a202c" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className="lucide lucide-search"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
            </DialogTrigger>
            <DialogContent className="bg-white">
                <VisuallyHidden.Root>
                    <DialogTitle>Search</DialogTitle>
                </VisuallyHidden.Root>
                <div className="flex flex-col items-start shrink-0">
                    <label className="text-text-primary font-sans font-semibold leading-[140%] text-[16px]">Search</label>
                    <input 
                        placeholder="" 
                        autoFocus 
                        className="w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey"
                        value={query}
                        onKeyDown={(e) => {
                            if (e.key === "Enter") {
                                window.location.href = `/search?q=${encodeURIComponent(query)}`
                            }
                        }}
                        onChange={(e) => setQuery(e.target.value)}
                    />
                </div>
                <Button className="inline-block min-h-[50px] items-center justify-center px-7 py-3 gap-2 rounded-full whitespace-nowrap text-text-primary bg-brand-cyan hover:bg-brand-cyan/80" variant="outline" onClick={() => window.location.href = `/search?q=${encodeURIComponent(query)}`} size="lg">
                    <p className="text-text-primary font-sans text-[16px] leading-[140%] font-semibold">View Search Results</p>
                </Button>
            </DialogContent>
        </Dialog>
    )
}
