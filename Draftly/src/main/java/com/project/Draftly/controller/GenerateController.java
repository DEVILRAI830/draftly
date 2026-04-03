package com.project.Draftly.controller;


import com.project.Draftly.dto.GenerateRequest;
import com.project.Draftly.service.GenerateService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import com.project.Draftly.dto.GenerateRequest;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")

public class GenerateController {

    @Autowired
    public GenerateService service;

    @GetMapping("/history")
    public ResponseEntity<?> getHistory(){
        return ResponseEntity.ok(service.getHistory());
    }
    @PostMapping("/generate")
    public ResponseEntity<?> generate(@RequestBody GenerateRequest request){
        return ResponseEntity.ok(service.generateProject(request));
    }
}

